#!/usr/bin/env python3
"""Build site/index.html from site/template.html + data/*.json.

    python3 build.py

Inlines every dataset as `const DATA = {...}` so the page works from file:// and
GitHub Pages, and asserts the evidence rules the site depends on. A failed
assertion stops the build; fix the data, not the check.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TEMPLATE = ROOT / "site" / "template.html"
OUT = ROOT / "site" / "index.html"
EDGE_TYPES = {"list", "registry", "filing", "trade", "reported"}
LISTED_23NOV = {"msfusion", "megaspeed_my", "speedmatrix", "apex", "megaspeed_sg", "swiftdata", "megaspeed_th"}
CN_COUNTRIES = {"CN"}


def load(rel):
    return json.loads((ROOT / "data" / rel).read_text(encoding="utf-8"))


def is_url(u):
    return isinstance(u, str) and re.match(r"^https?://[^\s]+$", u) is not None


def check(cond, msg, errors):
    if not cond:
        errors.append(msg)


def main():
    data = {
        "entities": load("entities.json"),
        "timeline": load("timeline.json"),
        "cases": load("cases.json"),
        "scorecard": load("scorecard.json"),
        "questions": load("questions.json"),
        "v3notes": load("v3notes.json") if (ROOT / "data" / "v3notes.json").exists() else [],
        "charts": {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in sorted((ROOT / "data" / "charts").glob("*.json"))},
    }
    tpl = TEMPLATE.read_text(encoding="utf-8")
    errors = []

    ent = data["entities"]
    nodes = {n["id"]: n for n in ent["nodes"]}
    clusters = {c["id"] for c in ent["clusters"]}
    check(len(nodes) == len(ent["nodes"]), "duplicate node ids", errors)

    # every node needs a cluster, a position and well-formed sources
    m = re.search(r"/\*POS-START\*/const POS = (.*?);/\*POS-END\*/", tpl, re.S)
    check(m is not None, "POS block missing from template", errors)
    pos = json.loads(m.group(1)) if m else {}
    for nid, n in nodes.items():
        check(n.get("cluster") in clusters, f"node {nid}: unknown cluster {n.get('cluster')}", errors)
        check(nid in pos, f"node {nid}: no position in POS (run: node tools/layout.mjs)", errors)
        check(n.get("note"), f"node {nid}: missing note", errors)
        check(n.get("sources"), f"node {nid}: no sources", errors)
        for u in n.get("sources", []):
            check(is_url(u), f"node {nid}: bad source URL {u!r}", errors)
        for sid in n.get("sayari", []):
            check(re.match(r"^[A-Za-z0-9_-]{22}$", sid) is not None, f"node {nid}: malformed Sayari id {sid!r}", errors)
    for nid in pos:
        check(nid in nodes, f"POS has unknown node {nid}", errors)

    # every edge needs a known type, existing endpoints and sources
    for i, e in enumerate(ent["edges"]):
        tag = f"edge {i} {e.get('from')}→{e.get('to')}"
        check(e.get("type") in EDGE_TYPES, f"{tag}: bad type {e.get('type')!r}", errors)
        check(e.get("from") in nodes and e.get("to") in nodes, f"{tag}: unknown endpoint", errors)
        check(e.get("label"), f"{tag}: missing label", errors)
        check(e.get("sources"), f"{tag}: no sources", errors)
        for u in e.get("sources", []):
            check(is_url(u), f"{tag}: bad source URL {u!r}", errors)

    # documented dates (time slider): YYYY, YYYY-MM or YYYY-MM-DD only; since <= until
    DATE = re.compile(r"^\d{4}(-\d{2}(-\d{2})?)?$")
    def norm(d, end=False):
        return d + ("-12-31" if end else "-01-01") if len(d) == 4 else (d + ("-31" if end else "-01") if len(d) == 7 else d)
    for obj, tag in [(n, "node " + n["id"]) for n in ent["nodes"]] + [(e, f"edge {e['from']}→{e['to']}") for e in ent["edges"]]:
        for k in ("since", "until"):
            if k in obj:
                check(DATE.match(obj[k]) is not None, f"{tag}: bad {k} {obj[k]!r}", errors)
        if "since" in obj and "until" in obj:
            check(norm(obj["since"]) <= norm(obj["until"], True), f"{tag}: since after until", errors)
        for hx in obj.get("history", []):
            check(DATE.match(hx["date"]) is not None and hx.get("label"), f"{tag}: bad history entry {hx}", errors)
        for nm in obj.get("names", []):
            check(DATE.match(nm["until"]) is not None and nm.get("short") and nm.get("label"), f"{tag}: bad names entry {nm}", errors)
    for e in ent["edges"]:
        if e["type"] == "list":
            check("since" in e, f"list edge to {e['to']} needs a since date", errors)

    # Entity List rules (correction C1/C2)
    list_edges = [e for e in ent["edges"] if e["type"] == "list"]
    for e in list_edges:
        check(e["from"] == "bis_el", f"list edge must come from bis_el: {e}", errors)
    nov = {e["to"] for e in list_edges if "91 FR 76150" in e["label"]}
    check(nov == LISTED_23NOV, f"23 Nov 2026 list edges must be exactly the seven entities; got {sorted(nov)}", errors)
    check("pt_megaspeed_id" not in {e["to"] for e in list_edges}, "PT Megaspeed International Indonesia must NOT carry a list edge (C1)", errors)
    for nid, n in nodes.items():
        if n["group"] == "listed":
            check(nid in nov, f"node {nid} is group 'listed' but has no 23 Nov list edge", errors)

    # Visual rule: links into mainland China from outside it are press-reported only
    for e in ent["edges"]:
        a, b = nodes.get(e["from"]), nodes.get(e["to"])
        if a and b and b.get("country") in CN_COUNTRIES and a.get("country") not in CN_COUNTRIES and e["type"] in {"trade", "registry"}:
            # registry links from people or JP/HK holders into Chinese companies are ownership records, allowed
            if a["group"] not in {"person", "parent", "intermediary", "shell"}:
                errors.append(f"{e['from']}→{e['to']}: a {e['type']} edge into mainland China; the research shows these as reported only")

    # timeline
    tl = data["timeline"]["entries"]
    check([r["sort"] for r in tl] == sorted(r["sort"] for r in tl), "timeline not sorted", errors)
    for r in tl:
        check(r["threads"] and all(t in data["timeline"]["threads"] for t in r["threads"]), f"timeline {r['date']}: bad thread", errors)
        check(r["ps"] in {"P", "S", "P/S"}, f"timeline {r['date']}: bad P/S", errors)
        check(all(is_url(u) for u in r["sources"]) and r["sources"], f"timeline {r['date']}: bad sources", errors)

    # scorecard entities exist and each flag has a source
    flag_ids = {f["id"] for f in data["scorecard"]["flags"]}
    for en in data["scorecard"]["entities"]:
        check(en["id"] in nodes, f"scorecard: unknown entity {en['id']}", errors)
        for hit in en["hits"]:
            check(hit["flag"] in flag_ids, f"scorecard {en['id']}: unknown flag {hit['flag']}", errors)
            check(hit["sources"] and all(is_url(u) for u in hit["sources"]), f"scorecard {en['id']}/{hit['flag']}: bad sources", errors)

    # chart numbers that the copy quotes
    ep = data["charts"]["epoch"]["quarters"]
    win = [q for q in ep if q["window"]]
    check(abs(sum(q["value"] for q in win) / 1e6 - 3750.1) < 0.1, "Epoch window value must sum to $3,750.1M", errors)
    check(sum(q["units"] for q in win) == 35490, "Epoch window units must sum to 35,490", errors)
    sm = data["charts"]["speedmatrix"]
    aiv = sum(p[1] for p in sm["suppliers"][0]["parts"])
    check(aiv == 1422, f"Aivres records must total 1,422 (got {aiv})", errors)
    nv = {y["fy"]: y for y in data["charts"]["nvidia_sg"]["years"]}
    check(round(100 * nv["FY2025"]["singapore"] / nv["FY2025"]["total"], 1) == 18.1, "Nvidia FY2025 Singapore share must be 18.1%", errors)
    check(len(data["questions"]) == 17, "expected Q1–Q17", errors)
    mo = data["charts"].get("speedmatrix_monthly")
    if mo:
        check(sum(r["total"] for r in mo["months"]) == sm["total"], "monthly Speedmatrix series must sum to the 2,033 total", errors)
        check(sum(r["aivres"] for r in mo["months"]) == aiv, "monthly Aivres rows must sum to 1,422", errors)
        check(sum(r["giga"] for r in mo["months"]) == sum(p[1] for p in sm["suppliers"][1]["parts"]), "monthly Giga rows must match the supplier chart", errors)
    for c in data["cases"].get("tracker", []):
        check(c["stage"] in (0, 1, 2, 3, 4) and c.get("plea") in (None, "guilty", "not guilty"), f"tracker row {c['who']}: bad stage/plea", errors)
        check(c.get("outcome") or c.get("next"), f"tracker row {c['who']}: needs next or outcome", errors)
    for x in data["v3notes"]:
        check(x["sources"] and all(is_url(u) for u in x["sources"]), f"v3 note {x['title']}: bad sources", errors)

    if errors:
        print("BUILD FAILED:\n  - " + "\n  - ".join(errors))
        sys.exit(1)

    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    assert "/*__DATA__*/" in tpl
    OUT.write_text(tpl.replace("/*__DATA__*/", "const DATA = " + payload + ";"), encoding="utf-8")
    print(f"built {OUT.relative_to(ROOT)}: {len(nodes)} nodes, {len(ent['edges'])} edges "
          f"({', '.join(f'{t} {sum(1 for e in ent['edges'] if e['type'] == t)}' for t in sorted(EDGE_TYPES))}), "
          f"{len(tl)} timeline entries, {len(data['charts'])} charts")


if __name__ == "__main__":
    main()
