# Preferred Partner: specification (v2)

## Build

`python3 build.py` reads `site/template.html` and every file in `data/`. It validates them and writes `site/index.html` with `const DATA = {entities, timeline, cases, scorecard, questions, charts}` inlined in place of the `/*__DATA__*/` marker. The output is a single self-contained HTML file that works from `file://` and GitHub Pages. No external scripts, fonts or libraries are loaded.

Map positions live in the template between `/*POS-START*/` and `/*POS-END*/` as `const POS = {id: [x, y]}` on a 1400 × 960 canvas. Positions can be edited by hand. `node tools/layout.mjs [iterations] [seed] [fresh]` recomputes them by simulated annealing inside each cluster's region, penalising label overlaps, edges through nodes, edge–label crossings and edge crossings. The `REGIONS` and `wrapLabel()` definitions in the template and in `tools/layout.mjs` must match.

## Data model

### `data/entities.json`

```jsonc
{
  "meta": {"as_of": "2026-11-30", "research": "...", "evidence_types": {...}},
  "clusters": [{"id": "listed", "label": "Listed Megaspeed group & holding companies"}, ...],
  "nodes": [{
    "id": "speedmatrix",            // stable id
    "label": "Speedmatrix Sdn Bhd", // full name (panel, search)
    "short": "Speedmatrix",         // map label (wrapped at 16 chars)
    "country": "MY",
    "group": "listed",              // listed | subsidiary | parent | shell | intermediary | person | enduse | partner | oem | regulator | front
    "cluster": "listed",            // layout region
    "key": true,                    // shown in the simplified default view
    "identifiers": ["MY reg. 202401005674", "inc. 7 Feb 2024"],
    "sayari": ["mT36ZKxU6CJ3k_iSvPbE7g"],
    "status": ["listed", "not charged", "under investigation (MY)"],
    "note": "...",                  // neutral, sourced, with denials / not-charged language
    "sources": ["https://..."]
  }],
  "edges": [{
    "from": "megaspeed_sg", "to": "speedmatrix",
    "type": "registry",             // list | registry | filing | trade | reported
    "label": "owns 100%",
    "former": true,                 // optional: historical relationship, drawn faded
    "sources": ["https://..."]
  }]
}
```

**Entity List modelling.** Listing is stored as `list` edges from a single `bis_el` node, each labelled with its rule (for example "Entity List, eff. 23 Nov 2026 (91 FR 76150)"). The red ring is *derived* from those edges rather than kept in a separate hand-maintained set. That makes the error behind correction C1 (a ring on the wrong Megaspeed entity) impossible without a sourced edge to back it, and lets the panel show which rule applies. The edges are hidden by default to keep eight long red lines out of the densest cluster. They are drawn when the BIS node or a listed node is selected, or when *BIS Entity List* is ticked.

**`filing` vs `registry`.** HKEX, SEC and Bursa disclosures are official but are not company registers, so v2 gives them their own type.

### Other datasets

- `timeline.json`: `{threads, note, entries: [{date, sort, text, threads[], ps: P|S|P/S, sources[], key, scheduled}]}`. `sort` is an ISO-like key; the build checks the entries are in order.
- `cases.json`: `{as_of, note, main: [{name, court, defendants, value, route, disguise, status: [[who, what]], next, sources}], compact: [...], nonus: [...]}`.
- `scorecard.json`: `{flags: [{id, label, desc}], entities: [{id, name, listed, hits: [{flag, fact, sources}]}], caveat}`.
- `questions.json`: `[{id: "Q1", q, resolve}]` (Q1–Q17).
- `charts/epoch.json`, `charts/nvidia_sg.json`, `charts/speedmatrix.json`, `charts/bis.json`: each has a `title` (one-line takeaway), source, `caveat`, and the series used by the chart.

## Build-time checks

The build fails if any of the following is true:
- an edge type is unknown, an endpoint is missing, or a label or sources are missing;
- a node lacks a cluster, a POS position, a note or sources;
- any source is not an http(s) URL, or a Sayari ID is malformed;
- the 23 Nov 2026 list edges are not exactly MSFusion, Megaspeed (MY), Speedmatrix, Apex, Megaspeed (SG), Swiftdata and Megaspeed (TH), or the Indonesian PT has a list edge, or a node in group `listed` lacks a list edge;
- a `trade` or `registry` edge runs from a non-Chinese company into a mainland-China node (the research shows those links as press-reported only);
- the timeline is out of order, or an entry has an unknown thread or P/S value;
- a scorecard mark lacks a source;
- the Epoch window no longer sums to $3,750.1M and 35,490 units, Aivres no longer totals 1,422 records, the Nvidia FY2025 Singapore share is no longer 18.1%, or the open questions are not exactly 17.

## Page sections

1. Header: last-updated banner, "What changed in v2".
2. The argument: disclaimer, core argument, dates to watch.
3. The network: search, cluster filter, evidence filter, key/all toggle, legend, evidence-gap note, map, detail panel (a side column at ≥1500px, a bottom-right drawer below that), and footnote 1 on the "Pt Megaspeed International" name.
4. Findings: eight cards with evidence tags and caveats.
5. What the numbers show (and don't): four charts with tooltips and table views; ResizeObserver redraws them at real pixel sizes.
6. Timeline: thread filters and a milestones-only toggle.
7. Cases: DOJ case cards, smaller US cases, non-US cases.
8. Proxy scorecard: an entity × indicator grid; each mark is a button that reveals the fact and its source.
9. Adversarial lens: Ronin and Ethereum comparisons, plus the v2 paragraph.
10. Open questions Q1–Q17 (never presented as findings).
11. Corrections C1–C10.
12. Method & sources.

## Accessibility

- Every control is a native button, input, select or checkbox. Map nodes are focusable (`tabindex=0`, `role=button`) and open with Enter or Space; Esc clears the selection.
- The detail panel is an `aria-live` region, and its connection list makes every edge reachable by keyboard.
- Charts carry `role=img` with a text description, plus a table view.
- Colour is never the only encoding: reported edges are dashed, historical edges faded, listed nodes ringed, and evidence tags are labelled.
- The categorical edge palette was checked for lightness, chroma, CVD separation and contrast.
- Verified at 1280, 768 and 360px with no page-level horizontal overflow. The map pans inside its own frame on narrow screens.
