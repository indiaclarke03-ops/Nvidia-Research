# Preferred Partner (v3)

**AI-chip export controls run on a reputation system: partner tiers, end-user certification and trusted lists. In an adversarial environment, that reputation layer is the attack surface.**

Preferred Partner maps the 2025–26 Nvidia AI-chip diversion saga with Sayari and Tavily: who owns whom, what shipped where, who has been listed or charged, and how strong the evidence is for each link. It was built for the *Designing Systems for Adversarial Environments* week (NYU CGA, Ethical Tech CoLab).

Data as of **30 Nov 2026**. Open `site/index.html` directly, or the GitHub Pages site (the root `index.html` redirects to `site/`).

> Being on the map is not an accusation. Entity List placement is a BIS "significant risk" finding, not a criminal finding. Only guilty pleas and sentences are convictions. None of the Megaspeed-group companies has been charged, and Megaspeed, Alibaba, Gigabyte, Supermicro and Aperia all deny wrongdoing.

## Findings

| # | Finding | Evidence | Key caveat |
|---|---|---|---|
| 1 | BIS listed a Malaysian subsidiary (Megaspeed International Sdn Bhd) under the Indonesian-style name "Pt Megaspeed International" | list, registry | The identification is our inference; BIS gives no per-entity reasoning |
| 2 | An Alibaba unit (Apex) holds a charge over the listed Speedmatrix's IT equipment and IP | registry (via press), reported, list | Prepayments of this kind are common; Alibaba calls the listing "erroneous" |
| 3 | Dell, Supermicro and Gigabyte hardware turned up at one Huang-linked Shanghai site | reported, registry | Bloomberg has no evidence Megaspeed diverted hardware there; Supermicro denies any link |
| 4 | All of Megaspeed's shares moved to a weeks-old holding company in under 30 days; its later address was an interior-design firm | registry, reported | Megaspeed says Huang Le left in Aug 2025 |
| 5 | China recorded six times the value Malaysia declared for the same servers; the gap closed after Malaysia's permit rule | trade (national statistics) | Consistent with smuggling, not proof; the data names no companies |
| 6 | Aivres, about one-third owned by Inspur, supplies ~70% of Speedmatrix's inbound records | trade, reported, list | Aivres is not listed or accused; the shipments are legal exports into Malaysia |
| 7 | RiCloud AI became an Nvidia "preferred partner" within ~10 weeks of incorporation | registry, filing, reported | Not accused; its link to Yuxing's RiCloud Corp. is unresolved |
| 8 | Singapore's share of Nvidia's *billed* revenue reached 18%, but under 2% physically shipped there | filing | Billing location is not shipping location; Nvidia's reporting basis changed in Q3 FY2026 |

The core argument is that the most solid evidence is ordinary corporate plumbing, while the China leg is visible only in press reports and lender filings. Enforcement has acted on the routing layer (Malaysia's permit rule, the five-country licence rule, the Entity List), not the ownership layer (the Affiliates rule is suspended, and Aivres sits below its 50% line anyway).

## What's new in v3

- **A guided reading path for non-specialists.** It opens with a plain-language hero and "the story in three sentences", then a *Follow the hardware* diagram showing where the evidence turns from records to reporting. Next comes a five-level *How sure are we?* guide to the evidence types, then seven illustrated story chapters. Each chapter has an evidence tag, a "what we don't know" box and a link into the map.
- **The network over time:** a time slider and Play button rebuild the map month by month from Jan 2023. Only documented dates are used (company incorporations, share transfers, listings, record windows); undated links are shown throughout. Edges can carry a `history` of label changes, for example Megaspeed's Nvidia relationship going from Cloud Partner (Nov 2023) to the "no sell" list (Jun 2025). Nodes can carry earlier names, for example 7Road International before Mar 2023.
- **Map presets:** Key players · Who owns whom · Shipments into Malaysia · The Shanghai site · Blacklisted · Court cases · Nvidia partners.
- **New Sayari data:**
  - a monthly series of all 2,033 Speedmatrix inbound records (they peak Apr–Aug 2025 and drop ~88% in Sep 2025);
  - a check for any Aperia–Megaspeed link (none beyond mass-registration company secretaries);
  - VFO International resolved to its trading record, with its latest Speedmatrix shipment corrected to 12 Aug 2025.
- **Visual timeline** (four swimlanes, milestones by default), a **court-progress tracker** per defendant, and **glossary pop-ups** for jargon.

## Visual identity (v3)

The site uses a "case file / border checkpoint" look: near-black and white with a signal-yellow accent (`#ffd60a`), hazard stripes wherever the paper trail stops, condensed DIN-style headlines, and monospace labels for dates, tags and data. Cards and charts have hard 2px edges with offset shadows. Everything uses system font stacks, so nothing loads from outside and the page still works from `file://`. The evidence-line palette (registry `#2f6bff`, filing `#0f9d8a`, customs `#d97706`, list `#e5383b`, reported grey dashed) was checked for colour-vision separation and contrast. Reading aids include a progress bar, a chapter index, a highlighted one-line bottom line for each chapter, and dashed "Unknown" boxes.

## Features

- **Network map**: 64 nodes in six clusters (OEMs & Nvidia partners; suppliers, partners & RiCloud layer; the listed Megaspeed group; DOJ fronts; the Shanghai YRD site; Singapore Aperia prosecutions). It has five evidence types, a simplified key-node view with *Show all nodes*, search, a cluster filter, an evidence filter, and a detail panel with identifiers, status, notes, sources, connections and Sayari links. Deep links work: `#map=all`, `#node=speedmatrix`.
- **Findings**: eight cards, each with evidence tags and a caveat.
- **What the numbers show (and don't)**: four vanilla-SVG charts (Epoch AI mirror trade, Nvidia Singapore billing, Speedmatrix suppliers, BIS capacity vs scale). Each has a takeaway title, a source line, a caveat, hover tooltips and a table view.
- **Timeline**: 62 entries, filterable by thread (DOJ & court cases, BIS & policy, Nvidia governance, Megaspeed & Shanghai), with primary/secondary tags and milestones highlighted.
- **Cases**: DOJ case cards with status as of 30 Nov 2026 and next dates, plus smaller US and non-US cases.
- **Proxy scorecard**: eight indicators, including supplier concentration and shared officers/addresses (new in v2), with the documented fact and source behind every mark.
- **Adversarial lens**: comparisons with the Ronin bridge and Ethereum staking, plus the new v2 facts (the collateral pointing the wrong way, and identity churn).
- **Open questions** Q1–Q17, kept separate from findings, plus a **corrections** table C1–C10.

## Method

Entities and relationships come from Sayari (company registers and customs records). They were checked against Federal Register, DOJ, SEC, HKEX and Bursa documents and against press reporting found with Tavily. Every node and edge carries `sources`. Every edge carries one of five types:

| Type | Meaning | On the map |
|---|---|---|
| `list` | BIS Entity List / Federal Register | red; drawn when the BIS node or the target is selected, or the filter is ticked (a red ring always marks listed nodes) |
| `registry` | company registers (ACRA, SSM, ASIC, China SAIC) as served by Sayari | solid blue |
| `filing` | official corporate disclosures (HKEX, SEC, Bursa) | solid teal |
| `trade` | customs records in Sayari (Jan 2025–Feb 2026) | solid copper |
| `reported` | press, NGO or government statements, including charging documents | dashed grey |

Court statuses come from chipsmugglingtracker.org, which reads the dockets; they were not checked against PACER. The full research pass is archived at [`docs/research/nvidia-saga-research-2026-11-30.md`](docs/research/nvidia-saga-research-2026-11-30.md).

## Repository

```
index.html             → redirects to site/
site/template.html     → page source (HTML/CSS/vanilla JS). Edit this, not site/index.html
site/index.html        → built output (template + data inlined)
data/entities.json     → nodes, edges, clusters
data/timeline.json     → threaded timeline
data/cases.json        → DOJ case cards and smaller cases
data/scorecard.json    → proxy-scorecard indicators and entity flags
data/questions.json    → open questions Q1–Q17 (with v3 updates)
data/v3notes.json      → method notes for the v3 Sayari checks
data/raw/sayari_v3.json → raw v3 Sayari pull (monthly series, path checks, VFO)
data/charts/*.json     → chart datasets (epoch, nvidia_sg, speedmatrix, speedmatrix_monthly, bis)
build.py               → python3 build.py (inlines data/ into the template and runs the checks)
tools/layout.mjs       → optional: recompute map positions (node tools/layout.mjs)
docs/                  → concept, specification, research archive
```

`python3 build.py` refuses to build if:
- an edge lacks a type or sources;
- a node lacks a map position;
- the 23 Nov 2026 list edges aren't exactly the seven listed entities;
- the Indonesian PT carries a list edge;
- a trade or registry edge runs from a company outside China into mainland China;
- a quoted chart number (for example Epoch's $3,750.1M) no longer matches its dataset.

No frameworks or dependencies. The site works from `file://` and on GitHub Pages.
