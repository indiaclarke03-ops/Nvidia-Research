// Optional helper (not part of the build): computes node positions for the network map
// and rewrites the POS block in site/template.html between the POS-START / POS-END markers.
// Usage: node tools/layout.mjs [iterations] [seed]
// Positions stay hand-editable in the template; re-running this overwrites them.
import fs from 'node:fs';

const ROOT = new URL('..', import.meta.url).pathname;
const data = JSON.parse(fs.readFileSync(ROOT + 'data/entities.json', 'utf8'));
const tplPath = ROOT + 'site/template.html';
const tpl = fs.readFileSync(tplPath, 'utf8');

// Must match REGIONS and wrapLabel() in site/template.html
const REGIONS = {
  oem:      [20, 40, 340, 420],
  supply:   [20, 440, 340, 940],
  listed:   [360, 40, 920, 640],
  doj:      [360, 660, 920, 940],
  shanghai: [940, 40, 1380, 620],
  aperia:   [940, 640, 1380, 940],
};
const CH = 7.1, LH = 15; // approx char width & line height at 13.5px
function wrapLabel(s, max = 16) {
  const words = s.split(' '); const lines = []; let cur = '';
  for (const w of words) {
    if (cur && (cur + ' ' + w).length > max) { lines.push(cur); cur = w; } else cur = cur ? cur + ' ' + w : w;
  }
  if (cur) lines.push(cur);
  return lines;
}

const iters = +(process.argv[2] || 400000);
let seed = +(process.argv[3] || 7);
const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;

const nodes = data.nodes.map((n) => {
  const lines = wrapLabel(n.short);
  const w = Math.max(...lines.map((l) => l.length)) * (n.key ? 7.9 : CH) + 10;
  return { id: n.id, c: n.cluster, r: n.key ? 13 : 10, w, h: lines.length * LH + 2 };
});
const idx = Object.fromEntries(nodes.map((n, i) => [n.id, i]));
const edges = data.edges.filter((e) => e.type !== 'list' || e.to === '__never__').map((e) => [idx[e.from], idx[e.to]]);
const inc = nodes.map(() => []);
edges.forEach((e, k) => { inc[e[0]].push(k); inc[e[1]].push(k); });

// initial grid inside each region
const P = nodes.map(() => [0, 0]);
for (const [cid, [x0, y0, x1, y1]] of Object.entries(REGIONS)) {
  const members = nodes.map((n, i) => [n, i]).filter(([n]) => n.c === cid);
  const cols = Math.max(2, Math.round(Math.sqrt(members.length * (x1 - x0) / (y1 - y0))));
  const rows = Math.ceil(members.length / cols);
  members.forEach(([n, i], k) => {
    const cx = k % cols, cy = Math.floor(k / cols);
    P[i] = [x0 + 60 + (cx + 0.5) * (x1 - x0 - 120) / cols, y0 + 45 + (cy + 0.5) * (y1 - y0 - 100) / rows];
  });
}
// honour existing POS from template as a start, if present
const m = tpl.match(/\/\*POS-START\*\/([\s\S]*?)\/\*POS-END\*\//);
if (m && process.argv[4] !== 'fresh') {
  try { const old = JSON.parse(m[1].replace(/^\s*const POS\s*=\s*/, '').replace(/;\s*$/, ''));
    nodes.forEach((n, i) => { if (old[n.id]) P[i] = old[n.id].slice(); }); } catch {}
}

function bounds(i, x, y) {
  const [x0, y0, x1, y1] = REGIONS[nodes[i].c]; const n = nodes[i];
  return [Math.max(x0 + n.w / 2 + 6, x0 + 20), Math.min(x1 - n.w / 2 - 6, x1 - 20), y0 + 56, y1 - n.h - n.r - 10];
}
function labelRect(i, x = P[i][0], y = P[i][1]) {
  const n = nodes[i]; return [x - n.w / 2, y + n.r + 3, x + n.w / 2, y + n.r + 3 + n.h];
}
function rectOverlap(a, b) {
  const w = Math.min(a[2], b[2]) - Math.max(a[0], b[0]); const h = Math.min(a[3], b[3]) - Math.max(a[1], b[1]);
  return w > 0 && h > 0 ? w * h : 0;
}
function segPointDist(ax, ay, bx, by, px, py) {
  const dx = bx - ax, dy = by - ay; const L = dx * dx + dy * dy || 1;
  let t = ((px - ax) * dx + (py - ay) * dy) / L; t = Math.max(0, Math.min(1, t));
  const qx = ax + t * dx, qy = ay + t * dy; return Math.hypot(px - qx, py - qy);
}
function segRect(ax, ay, bx, by, r) {
  // Liang-Barsky clip length
  let t0 = 0, t1 = 1; const dx = bx - ax, dy = by - ay;
  const p = [-dx, dx, -dy, dy], q = [ax - r[0], r[2] - ax, ay - r[1], r[3] - ay];
  for (let k = 0; k < 4; k++) {
    if (p[k] === 0) { if (q[k] < 0) return 0; } else {
      const t = q[k] / p[k]; if (p[k] < 0) { if (t > t1) return 0; if (t > t0) t0 = t; } else { if (t < t0) return 0; if (t < t1) t1 = t; }
    }
  }
  return (t1 - t0) * Math.hypot(dx, dy);
}
function cross(a, b, c, d) {
  const o = (p, q, r) => Math.sign((q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0]));
  return o(a, b, c) !== o(a, b, d) && o(c, d, a) !== o(c, d, b);
}
// cost terms involving node i
function local(i) {
  let c = 0; const [x, y] = P[i]; const Li = labelRect(i); const ni = nodes[i];
  for (let j = 0; j < nodes.length; j++) {
    if (j === i) continue; const [u, v] = P[j];
    const d = Math.hypot(x - u, y - v); if (d < 66) c += (66 - d) * 400;
    c += rectOverlap(Li, labelRect(j)) * 30;
    // my label vs their circle, their label vs my circle
    const nr = nodes[j].r + 3;
    c += rectOverlap(Li, [u - nr, v - nr, u + nr, v + nr]) * 30;
    c += rectOverlap(labelRect(j), [x - ni.r - 3, y - ni.r - 3, x + ni.r + 3, y + ni.r + 3]) * 30;
  }
  // edges incident to i against other nodes / labels / edges
  for (const k of inc[i]) {
    const [a, b] = edges[k]; const A = P[a], B = P[b];
    c += Math.hypot(A[0] - B[0], A[1] - B[1]) * 0.6;
    for (let j = 0; j < nodes.length; j++) {
      if (j === a || j === b) continue;
      const d = segPointDist(A[0], A[1], B[0], B[1], P[j][0], P[j][1]);
      if (d < nodes[j].r + 7) c += (nodes[j].r + 7 - d) * 300;
      c += segRect(A[0], A[1], B[0], B[1], labelRect(j)) * 8;
    }
    // own endpoint labels: edge leaving downward through own label is ok-ish; small cost
    for (let q = 0; q < edges.length; q++) {
      if (q === k) continue; const [c1, d1] = edges[q];
      if (c1 === a || c1 === b || d1 === a || d1 === b) continue;
      if (cross(A, B, P[c1], P[d1])) c += 25;
    }
  }
  // other edges against node i and its label
  for (let k = 0; k < edges.length; k++) {
    const [a, b] = edges[k]; if (a === i || b === i) continue;
    const A = P[a], B = P[b];
    const d = segPointDist(A[0], A[1], B[0], B[1], x, y);
    if (d < ni.r + 7) c += (ni.r + 7 - d) * 300;
    c += segRect(A[0], A[1], B[0], B[1], Li) * 8;
  }
  return c;
}
function total() { let s = 0; for (let i = 0; i < nodes.length; i++) s += local(i); return s; }

let T = 60;
for (let it = 0; it < iters; it++) {
  const i = Math.floor(rnd() * nodes.length);
  const old = P[i].slice(); const before = local(i);
  const step = 8 + T * 2.5;
  const [xa, xb, ya, yb] = bounds(i);
  P[i] = [Math.min(xb, Math.max(xa, old[0] + (rnd() - 0.5) * step)), Math.min(yb, Math.max(ya, old[1] + (rnd() - 0.5) * step))];
  if (rnd() < 0.05) { // occasional swap within cluster
    const j = Math.floor(rnd() * nodes.length);
    if (j !== i && nodes[j].c === nodes[i].c) {
      const bj = local(j); const pj = P[j].slice(); P[i] = pj; P[j] = old;
      const delta = local(i) + local(j) - before - bj;
      if (delta < 0 || rnd() < Math.exp(-delta / T)) continue; P[i] = old; P[j] = pj; continue;
    }
  }
  const delta = local(i) - before;
  if (!(delta < 0 || rnd() < Math.exp(-delta / T))) P[i] = old;
  T = Math.max(0.05, 60 * (1 - it / iters));
}

// report residual problems
let lab = 0, thru = 0, edgeLab = 0;
for (let i = 0; i < nodes.length; i++) for (let j = i + 1; j < nodes.length; j++) if (rectOverlap(labelRect(i), labelRect(j)) > 0) lab++;
for (const [a, b] of edges) for (let j = 0; j < nodes.length; j++) {
  if (j === a || j === b) continue;
  if (segPointDist(P[a][0], P[a][1], P[b][0], P[b][1], P[j][0], P[j][1]) < nodes[j].r + 4) thru++;
  if (segRect(P[a][0], P[a][1], P[b][0], P[b][1], labelRect(j)) > 0) edgeLab++;
}
console.log(`cost ${total().toFixed(0)} | label-label overlaps ${lab} | edges through nodes ${thru} | edge-label crossings ${edgeLab}`);

const out = {}; nodes.forEach((n, i) => { out[n.id] = [Math.round(P[i][0]), Math.round(P[i][1])]; });
const block = '/*POS-START*/const POS = ' + JSON.stringify(out) + ';/*POS-END*/';
if (m) fs.writeFileSync(tplPath, tpl.replace(m[0], block)); else console.log(block);
