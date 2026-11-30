# Fixing and expanding the Preferred Partner network map

The most important fix for "Preferred Partner" is about which entity BIS actually listed. The "Pt Megaspeed International" entry in the 23 Nov 2026 Entity List rule is filed under **Malaysia**. Its Johor and Klang addresses match **Megaspeed International Sdn. Bhd.** (MY reg. 202401026595), not the Jakarta company PT Megaspeed International Indonesia. The site should therefore drop any "list" edge to the Indonesian company ([govinfo FR 2026-23999](https://www.govinfo.gov/content/pkg/FR-2026-11-25/html/2026-23999.htm)). Four other dated facts on the site need correcting:

- **Affiliates rule:** it did **not** come back on 10 Nov 2026. Its suspension now runs to 10 Jan 2027 ([GT&S Law](https://www.globaltradeandsanctionslaw.com/bis-extends-suspension-affiliates-rule-january-2027)).
- **Hao Global:** Alan Hao Hsu has **not** been sentenced. His sentencing is now set for 26 May 2027 ([CST CS-003](https://chipsmugglingtracker.org/cases/CS-003)).
- **Jensen Huang's resignation:** accepted 11 Nov and announced 12 Nov.
- **His reinstatement:** voted 22 Nov and announced 23 Nov ([NVIDIA](https://nvidianews.nvidia.com/news/nvidia-board-reinstates-jensen-huang-as-president-ceo-and-board-director)).

The notes also support about 35 new nodes. Most of them sit in three clusters:

- **The rest of the BIS-listed group:** MSFusion, Apex (Alibaba), Megaspeed (Thailand), and the Cayman holding companies above them.
- **A Shanghai "Yangtze River Delta Project" cluster:** Bloomberg traced Hopper and Blackwell hardware from Dell, Supermicro and Gigabyte to this site. Registry data ties it back to Huang Le's family companies.
- **Aperia prosecutions and supplier nodes:** the Singapore Aperia defendants, plus the Chinese suppliers that show up in Speedmatrix's trade records.

None of the Megaspeed-group companies has been charged. Megaspeed, Alibaba, Gigabyte, Supermicro and Aperia all deny wrongdoing. Every new edge below carries one of the site's four evidence types so the map keeps its line between registry fact and allegation. The datasets in section 6 can be charted directly. The strongest is Epoch AI's Malaysia–China mirror-trade gap: **$3.75B recorded by China vs ~$0.6B declared by Malaysia** for April 2024–June 2025. Epoch says the gap is "consistent with" smuggling, not proof of it ([Epoch AI](https://epoch.ai/data-insights/malaysia-china-chip-smuggling)).

Conventions used throughout: "[list]" = Federal Register/BIS; "[registry]" = ACRA/SSM/ASIC/China SAIC records as served by Sayari, or an official corporate filing (HKEX, SEC, Bursa); "[trade]" = customs records in Sayari; "[reported]" = press, NGO or government statements. Sayari links are `https://graph.sayari.com/resource/entity/<id>`. Being on the Entity List is a BIS "significant risk" finding, not a criminal finding. Only guilty pleas and sentences are convictions.

---

## 1. Corrections: five factual errors on the current site

The biggest error is in the Megaspeed cluster. The rule lists seven entities: three under Malaysia, three under Singapore and one under Thailand. "Pt Megaspeed International" appears under **Malaysia**, at addresses in Eko Galleria Johor, Jalan Tapah Klang and Square Office Tower Johor Bahru. Speedmatrix is listed at the same three addresses ([govinfo](https://www.govinfo.gov/content/pkg/FR-2026-11-25/html/2026-23999.htm)). In Sayari, the Malaysian node Megaspeed International Sdn Bhd carries the alias "Pt Megaspeed International", holds those exact addresses and is tagged usa_bis. The Indonesian PT has Jakarta and Cikarang addresses and no BIS tag ([Sayari MY](https://graph.sayari.com/resource/entity/URvHx-DKHorck1VqtP1WTg); [Sayari ID](https://graph.sayari.com/resource/entity/PYinpvTxlr74auP7vyhhYA)). The "PT" prefix looks like a BIS naming error. That is our inference; BIS has not said so. The site should say this in a footnote rather than state it as fact.

The governance and policy dates also need tightening. Several sources date the DOJ/Commerce Megaspeed joint statement to 16 or 17 Nov, but the DOJ page itself reads "Updated November 18, 2026" ([DOJ](https://www.justice.gov/opa/pr/joint-statement-department-commerce-and-department-justice-megaspeed-investigation)).

The Affiliates rule needs its own fix. The site implies it is in force. It is not, and even if it were, it would probably not reach Aivres. The WSJ reported that Inspur holds about **33%** of Aivres, below the rule's 50% threshold ([Asia Times](https://asiatimes.com/2026/09/nvidia-chip-export-loophole-clouds-us-china-ai-summit-talks/)). That makes the Affiliates rule a weak explanation for any Aivres-related finding.

| # | What the site likely says / implies | Correct fact (as of 30 Nov 2026) | Source |
|---|---|---|---|
| C1 | PT Megaspeed International Indonesia sits in or near the listed cluster, with a "list" edge | BIS lists "Pt Megaspeed International" under **Malaysia** at Johor/Klang addresses = **Megaspeed International Sdn Bhd** (reg. 202401026595). Change the Indonesian PT's group to **subsidiary** (99% owned by Megaspeed SG, per filings reported by Business Times), not listed. Change Megaspeed International Sdn Bhd's group to **listed**, with note "listed under the name 'Pt Megaspeed International' (our identification)" | [govinfo FR 2026-23999](https://www.govinfo.gov/content/pkg/FR-2026-11-25/html/2026-23999.htm); [Sayari URvHx-…](https://graph.sayari.com/resource/entity/URvHx-DKHorck1VqtP1WTg); [Business Times](https://www.businesstimes.com.sg/companies-markets/telcos-media-tech/alibaba-megaspeed-financing-link-traced-singapore-malaysia-units-amid-nvidia-chip-scrutiny) |
| C2 | The listing covers Megaspeed "and affiliates" without the full roster | Exactly **7** entities: MSFusion Sdn Bhd, Pt Megaspeed International, Speedmatrix Sdn Bhd (MY); Apex Enterprise Solutions (Singapore) Pte Ltd, Megaspeed International Pte Ltd, Swiftdata Pte Ltd (SG); Megaspeed (Thailand) Co., Ltd (TH). Effective 23 Nov; published 25 Nov (91 FR 76150); presumption of denial; the first Entity List addition in more than 13 months | [govinfo](https://www.govinfo.gov/content/pkg/FR-2026-11-25/html/2026-23999.htm); [Export Practitioner](https://exportprac.com/stories/commerce-adds-alibaba-subsidiary-megaspeed-and-five-others-to-entity-list,15954) |
| C3 | Huang "resigned then reinstated" with no dates | Resignation **accepted 11 Nov**, **announced 12 Nov** (Kress interim CEO; Harvey C. Jones becomes the first-ever board chair). Reinstatement **voted 22 Nov** (8-K) and **announced 23 Nov**; the vote was unanimous and the board cited "input from senior levels of the United States government" | [NVIDIA CEO Transition](https://nvidianews.nvidia.com/news/nvidia-announces-ceo-transition); [NVIDIA reinstatement](https://nvidianews.nvidia.com/news/nvidia-board-reinstates-jensen-huang-as-president-ceo-and-board-director); [New World Times on 8-K](https://www.realnwtimes.com/article/nvidia-restores-jensen-huang-as-ceo-with-security-inquiry-still-open) |
| C4 | The Affiliates (50%) rule is loosely described as live, or as returning 10 Nov 2026 | Interim final rule 29/30 Sep 2025 (90 FR 47201); suspended 10 Nov 2025 for one year; suspension **extended through 10 Jan 2027** (FR 2026-22793, published 9 Nov 2026). Inspur's ~33% Aivres stake is below the 50% threshold in any case | [Botminds](https://www.botminds.ai/solutions/sanctions-ownership-and-control/bis-affiliates-rule-suspended); [Dechert](https://www.dechert.com/knowledge/onpoint/2026/10/bis-affiliates-rule--november-10-reimposition-remains-scheduled-.html); [GT&S Law](https://www.globaltradeandsanctionslaw.com/bis-extends-suspension-affiliates-rule-january-2027); [Asia Times](https://asiatimes.com/2026/09/nvidia-chip-export-loophole-clouds-us-china-ai-summit-talks/) |
| C5 | Hao Global sentenced (e.g. Feb 2026), or a Gong/Yuan joint trial | Hsu and Hao Global pleaded guilty 10 Oct 2025. Sentencing was originally 18 Feb 2026, then reset to 5 Mar, 19 Aug and 16 Dec 2026, and now **26 May 2027**. Gong was **sentenced to time served**. Yuan's case is stalled on a government appeal to the Fifth Circuit after evidence was suppressed. There is no joint trial | [DOJ](https://www.justice.gov/opa/pr/us-authorities-shut-down-major-china-linked-ai-tech-smuggling-network); [CST CS-003](https://chipsmugglingtracker.org/cases/CS-003) |
| C6 | Megaspeed "founded 2023" | The Singapore entity was incorporated **28 Sep 2015** as 7Road International Pte Ltd (UEN 201535940Z) and renamed Megaspeed in March 2023. "Founded 2023" (Bloomberg) refers to the rebrand or takeover | [Sayari FN6-…](https://graph.sayari.com/resource/entity/FN6-5HO_izVKgXRmQfy1jg); [Reuters via Euronext](https://live.euronext.com/en/financial-news/what-we-know-about-megaspeed-singapore-based-customer-nvidia) |
| C7 | Huang Le labelled "CEO" with no qualification | Use: "controlling shareholder from Mar 2023 (C4ADS); managing director for ~8 months to Nov 2023 (Reuters, citing filings); Megaspeed says she 'officially left' 30 Aug 2025." The DOJ/Commerce statement refers to an interview with her as CEO in June 2025, so attribute that title to the statement if it is used | [Kathmandu Post/Reuters](https://kathmandupost.com/world/2026/11/16/megaspeed-says-alice-huang-left-the-company-in-august-2025); [Euronext/Reuters](https://live.euronext.com/en/financial-news/what-we-know-about-megaspeed-singapore-based-customer-nvidia); [DOJ](https://www.justice.gov/opa/pr/joint-statement-department-commerce-and-department-justice-megaspeed-investigation) |
| C8 | Shanghai data center implied to be supplied by Supermicro | Bloomberg's pledge filings list 22 Dell (H800, bought by Aperia), 52 Supermicro and 119 Gigabyte servers. **Supermicro denies any connection** to the facility. Show all three OEMs, each with an attributed denial or response | [Dealroom/Bloomberg](https://app.dealroom.co/news/note/chinese-firm-founded-by-alice-huang-obtained-banned-nvidia-chips-at-a-shanghai-data-centre-bloomberg-reports); [RFI/bannedbook](https://www.bannedbook.org/bnews/taiwannews/20261113/2380662.html) |
| C9 | DOJ/Commerce statement dated 16 or 17 Nov | The DOJ page reads "Updated November 18, 2026". Show it as "16–18 Nov (DOJ page updated 18 Nov)" | [DOJ](https://www.justice.gov/opa/pr/joint-statement-department-commerce-and-department-justice-megaspeed-investigation) |
| C10 | Speedmatrix–Aivres shipment count (~1,424) attributed to a single entity | Sayari splits it across two Aivres name variants: 1,294 + 128 = 1,422 receiver-side records. The buyer-side pair count is 1,424 | Sayari [AyIzh…](https://graph.sayari.com/resource/entity/AyIzhROGRdxVhVGRWL0WnQ), [p9aA1…](https://graph.sayari.com/resource/entity/p9aA1h4SjcNJk2MekYFu_g) |

---

## 2. New entities: ~35 nodes in four clusters

The new nodes fall into four clusters: the rest of the listed Megaspeed group and its financiers; Huang Le's Shanghai companies around the Yangtze River Delta Project; the Singapore Aperia prosecutions; and the supplier and partner layer seen in trade and HKEX data. Notes are written to drop straight into the site. Megaspeed (Thailand) has no registry data in Sayari. Its node comes only from list data, and its ownership comes from filings reported by Business Times.

### 2a. Listed group, holding companies and officers

| id | label | country | group | identifiers | Sayari ID | note | sources |
|---|---|---|---|---|---|---|---|
| `msfusion` | MSFusion Sdn. Bhd. | MY | listed | MY reg. 202401009375; inc. 7 Mar 2024 | iIGaqak0QygB_eecCv2FTQ | Entity List 23 Nov 2026. Formerly 100% held by Speedmatrix and then Megaspeed SG; now 100% held by WFCT Cayman. Bought 52.5 acres in Kota Tinggi for a data centre (RM263.2m). Not charged. | [Sayari](https://graph.sayari.com/resource/entity/iIGaqak0QygB_eecCv2FTQ); [EdgeProp](https://www.edgeprop.my/content/1917373/crescendo-receives-balance-payment-rm263m-johor-data-centre-land-sale); [govinfo](https://www.govinfo.gov/content/pkg/FR-2026-11-25/html/2026-23999.htm) |
| `apex` | Apex Enterprise Solutions (Singapore) Pte Ltd | SG | listed | UEN 202328612H; inc. 19 Jul 2023 | kgOzK8ClxChEhBBegmWmcQ | Alibaba-owned procurement unit (Reuters/BT), on the Entity List since 23 Nov 2026. Reportedly prepaid ~US$4.2bn for SE Asian compute and holds a charge over Speedmatrix assets. Alibaba calls the listing "erroneous" and says Apex "has never diverted" chips. | [Sayari](https://graph.sayari.com/resource/entity/kgOzK8ClxChEhBBegmWmcQ); [Business Times](https://www.businesstimes.com.sg/companies-markets/telcos-media-tech/us-blacklists-alibaba-owned-company-setback-ai-ambitions); [Independent/Reuters](https://www.the-independent.com/asia/china/profile-megaspeed-ai-nvidia-scandal-b3091114.html) |
| `cloud_intel_cayman` | Cloud Intelligence (Cayman) Holding Ltd | KY | parent | c/o Vistra (Cayman) | 9ivSnip4LH4PBd0tjV0lcA | 100% shareholder and ACRA-recorded immediate holding company of Apex. | [Sayari](https://graph.sayari.com/resource/entity/9ivSnip4LH4PBd0tjV0lcA); [Business Times](https://www.businesstimes.com.sg/companies-markets/telcos-media-tech/alibaba-megaspeed-financing-link-traced-singapore-malaysia-units-amid-nvidia-chip-scrutiny) |
| `alibaba` | Alibaba Group | CN | parent | NYSE: BABA / HKEX 9988 | — | Reported ultimate parent of Apex. Not listed or charged; denies any diversion by Apex. | [Business Times](https://www.businesstimes.com.sg/companies-markets/telcos-media-tech/us-blacklists-alibaba-owned-company-setback-ai-ambitions) |
| `megaspeed_th` | Megaspeed (Thailand) Co., Ltd. | TH | listed | none in Sayari (DBD no. unknown) | 0zUxR6GkANFU7u5pxANFRw (list); hQbwuakMImkx8B3YhbGlcw (trade name) | Entity List 23 Nov 2026, with aliases "7Road International". 99.99% owned by Megaspeed SG per filings reported by Business Times. Receives goods from Speedmatrix. Not charged. | [govinfo](https://www.govinfo.gov/content/pkg/FR-2026-11-25/html/2026-23999.htm); [Business Times](https://www.businesstimes.com.sg/companies-markets/telcos-media-tech/alibaba-megaspeed-financing-link-traced-singapore-malaysia-units-amid-nvidia-chip-scrutiny) |
| `megaspeed_au` | Megaspeed Australia Pty Ltd | AU | subsidiary | ACN 682838713; ABN 84682838713; inc. 4 Dec 2024 | 9N2Dh4EYOE2zTmNTiWU5Dg | 100% owned by Megaspeed SG; director Kai Kang. Not listed. | [Sayari](https://graph.sayari.com/resource/entity/9N2Dh4EYOE2zTmNTiWU5Dg) |
| `wfct_cayman` | WFCT Cayman Holdings Ltd | KY | shell | none in Sayari | I8IaygQ--6o2L3Fgq6f9Hw | Current 100% shareholder of MSFusion (36,000,001 shares). Owners unknown. | [Sayari](https://graph.sayari.com/resource/entity/I8IaygQ--6o2L3Fgq6f9Hw); [Malaysia Corporate](https://themalaysiacorporate.com/2026/11/14/kontroversi-nvidia-megaspeed-menteri-miti-digesa-siasat-peranan-el-regina-tajudin-dan-tan-yong-pong-dalam-urus-niaga-speedmatrix-msfusion) |
| `7road_hk` | 7Road International HK Ltd | HK | parent | — | 2tnN1g-2O6Y6qClgUtLmCQ | Former 100% shareholder of Megaspeed SG (then named 7Road International Pte Ltd). *(Confirm whether the site already has this node; it is on the existing list.)* | [Sayari](https://graph.sayari.com/resource/entity/2tnN1g-2O6Y6qClgUtLmCQ) |
| `kang_kai` | Kang Kai / Kai Kang | AU/MY/SG | person | — | k5QS4OL7gu9HO0uOSh9mQA; ZuQqkmTs4PHCJZKhvgYuQw | Director of Megaspeed International Sdn Bhd and (as "Kai Kang") of Megaspeed Australia. Probably one person, but Sayari has not merged the two nodes. Not charged. | [Sayari MY](https://graph.sayari.com/resource/entity/k5QS4OL7gu9HO0uOSh9mQA); [Sayari AU](https://graph.sayari.com/resource/entity/ZuQqkmTs4PHCJZKhvgYuQw) |
| `el_regina` | El Regina bte Tajudin | MY | person | — | 8DzR42jvMqPX6VOxhF2bug | Director of MSFusion and of Megaspeed International Sdn Bhd. Not charged. | [Sayari](https://graph.sayari.com/resource/entity/8DzR42jvMqPX6VOxhF2bug) |
| `monster_inv` | Monster Investment Pte Ltd | SG | shell | partial UEN XXXXX675B | HRXwmW686FKTYoyvrpdB4Q | Tan Yong Pong is director and 100% shareholder. HK01 reports it holds 28.7% of GAMONSTER Inc. (Taiwan). | [Sayari](https://graph.sayari.com/resource/entity/HRXwmW686FKTYoyvrpdB4Q); [HK01](https://global.hk01.com/01%E4%BE%A6%E6%9F%A5/60410841/) |
| `vfo_intl` | VFO International Group | HK | intermediary | — | (pull ID) | HK01 reports it is Huang Le's Hong Kong company. Ships to Speedmatrix (10 records, latest 6 Jun 2025) and trades with PT Megaspeed Indonesia. Not listed or charged. | [HK01](https://global.hk01.com/01%E4%BE%A6%E6%9F%A5/60410841/); Sayari trade |
| `crescendo` | Crescendo Development Sdn Bhd | MY | intermediary | Bursa-listed group | — | Seller of the Kota Tinggi land to MSFusion (SPA Aug 2025; balance paid 9 Sep 2026). Its filing calls MSFusion a Megaspeed subsidiary. No allegation against it. | [EdgeProp](https://www.edgeprop.my/content/1917373/crescendo-receives-balance-payment-rm263m-johor-data-centre-land-sale); [The Edge](https://theedgemalaysia.com/node/816072) |

Optional officer nodes: Tan Shi Yun ([Uf3RT…](https://graph.sayari.com/resource/entity/Uf3RTBonGaT7lP2Z89IQYQ)) and Lim Ting Nan ([FMmpt…](https://graph.sayari.com/resource/entity/FMmpt5O90Nd6DVqgWZk7hQ)) are Speedmatrix directors whose current or former status is unconfirmed. Ang Kong Siang is the secretary of all three listed Malaysian entities, but Sayari's mass-registration flag marks him as a corporate-secretarial agent, so he should be a tooltip, not a node. Do not create nodes for the duplicate "MEGASPEED INTERNATIONAL PTE LTD" person records typed MYS in Sayari. They are unresolved SSM duplicates of Megaspeed SG.

### 2b. The Shanghai Yangtze River Delta cluster

This cluster rests on two Bloomberg investigations. The first (13 Nov 2026) traced a January 2025 pledge of 193 servers worth ¥485M by a subsidiary of Shanghai Longteng, the company Huang Le founded. The second (27 Nov 2026) found a Gigabyte-built GB300 NVL72 rack pledged by Shanghai Shuoyao for a 96M-yuan loan ([Post Guam/Bloomberg](https://www.postguam.com/news/world/nvidia-blackwell-tech-used-at-china-site-tied-to-alice-huang/article_4c98edf3-1830-4240-b8ce-1548ad7da6c6.html)). Sayari registry data independently confirms several of the ownership links. Bloomberg also says **it has no evidence that Megaspeed itself diverted hardware there**, and that Huang Le's personal involvement in the purchases has not been established ([Dealroom/Bloomberg](https://app.dealroom.co/news/note/chinese-firm-founded-by-alice-huang-obtained-banned-nvidia-chips-at-a-shanghai-data-centre-bloomberg-reports)). Both caveats belong in the node notes.

| id | label | country | group | identifiers | Sayari ID | note | sources |
|---|---|---|---|---|---|---|---|
| `shuoyao` | Shanghai Shuoyao Technology Co. (上海硕曜科技) | CN | enduse | USCC 91310117MA1J5GQE74; reg. 11 Aug 2021 | 6Pr8yRdrOHr7K9y1PlNxGQ | Pledged a Gigabyte GB300 NVL72 rack at the YRD Project for a 96M-yuan loan from Shanghai Innovation Bank (Bloomberg). Former chairman Huang Yu. Says it is a Megaspeed service provider in "ordinary commercial cooperation." Not charged. | [Sayari](https://graph.sayari.com/resource/entity/6Pr8yRdrOHr7K9y1PlNxGQ); [Post Guam/Bloomberg](https://www.postguam.com/news/world/nvidia-blackwell-tech-used-at-china-site-tied-to-alice-huang/article_4c98edf3-1830-4240-b8ce-1548ad7da6c6.html) |
| `kezhan` | Shanghai Kezhan Technology Co. (上海科栈科技) | CN | enduse | USCC 91310117MAC9KRD88W; reg. 20 Feb 2023 | iorEBBwVFX6tIxYfNxUJpQ | Listed a GB200 server and 32 Gigabyte-prefix H200 servers at the site for a 90M-yuan loan. Received an $11M Malaysia→Shanghai air shipment declared as "storage chassis" (May 2025, per Bloomberg). Not charged. *Chinese-name match is by Sayari data only.* | [Sayari](https://graph.sayari.com/resource/entity/iorEBBwVFX6tIxYfNxUJpQ); [Post Guam/Bloomberg](https://www.postguam.com/news/world/nvidia-blackwell-tech-used-at-china-site-tied-to-alice-huang/article_4c98edf3-1830-4240-b8ce-1548ad7da6c6.html) |
| `nexpower_jp` | NeXPower Japan K.K. | JP | parent | — | UqX-PJ0rFeG4Gti9S5PgCw | Ultimate holder of Kezhan's 83.33% via 北海瑞博 and 上海星穹和创. Caixin (via Bloomberg) reports Huang Le controls it; this is single-sourced and unverified. NeXPower could not be reached. | [Sayari](https://graph.sayari.com/resource/entity/UqX-PJ0rFeG4Gti9S5PgCw); [Post Guam](https://www.postguam.com/news/world/nvidia-blackwell-tech-used-at-china-site-tied-to-alice-huang/article_4c98edf3-1830-4240-b8ce-1548ad7da6c6.html) |
| `beihai_ruibo` | Beihai Ruibo Investment Consulting (北海瑞博) | CN | shell | — | tVRtDfgm3Fq8rcGe5IfIXg | 83.3333% shareholder of Kezhan. | [Sayari](https://graph.sayari.com/resource/entity/tVRtDfgm3Fq8rcGe5IfIXg) |
| `xinla` | Shanghai Xinla Network Tech (上海辛辣网络科技) | CN | intermediary | USCC 91310104MA1FR1FAXW | 3K_ji9AC1-qCg2Fp0xSjZg | 16.6667% shareholder of Kezhan; held by Hawthorn Vale Holdings (HK). Fits Bloomberg's account of a 7Road unit bought from Huang in 2019. | [Sayari](https://graph.sayari.com/resource/entity/3K_ji9AC1-qCg2Fp0xSjZg); [Post Guam](https://www.postguam.com/news/world/nvidia-blackwell-tech-used-at-china-site-tied-to-alice-huang/article_4c98edf3-1830-4240-b8ce-1548ad7da6c6.html) |
| `longteng_group` | Shanghai Longteng Intelligent Computing Data Group (上海珑腾智算数据集团) | CN | parent | USCC 91310000MA1JL6PA8F; reg. 15 Feb 2016 | kJYBZY8uLEttQCKUYU93pA | Founded by Huang Le; she transferred her stake to Huang Yu in 2017 per the press. Sayari still shows her at 99% and as chairman, which is probably a stale snapshot. A subsidiary pledged 193 servers (¥485M) in Jan 2025. Did not respond to Bloomberg. | [Sayari](https://graph.sayari.com/resource/entity/kJYBZY8uLEttQCKUYU93pA); [RFI/bannedbook](https://www.bannedbook.org/bnews/taiwannews/20261113/2380662.html) |
| `longjie_yaoteng` | Shanghai Longjie (Yaoteng) | CN | enduse | not found in Sayari | — | Longteng subsidiary (shares a parent with Shuoyao). Reported pledgor of 193 servers in Jan 2025 and borrower of 200M yuan against Supermicro/Dell Hopper servers. Unreachable. | [Communications Today](https://www.communicationstoday.co.in/firm-linked-to-alice-huang-procured-restricted-nvidia-chips-in-china/); [Seoul Economic Daily](https://en.sedaily.com/world/2026/11/29/nvidia-blackwell-servers-pledged-as-loan-collateral-in-china) |
| `century_longteng` | Shanghai Century Longteng Data Tech (上海世纪珑腾) | CN | intermediary | USCC 91310117MA1J5E3W2D | CIaZZC3k1x5vuIHpIE-48g | Holds 8.71% of Shuoyao and shares its building. 100% owned by Zhejiang Century Huatong (part of the 002602.SZ group). | [Sayari](https://graph.sayari.com/resource/entity/CIaZZC3k1x5vuIHpIE-48g) |
| `century_huatong` | Zhejiang Century Huatong Enterprise Mgmt | CN | parent | group: 002602.SZ | (pull ID) | 100% parent of Century Longteng. The FT reportedly describes Century Huatong executives as a second layer of the network (via zh-Wikipedia; not verified at the source). | [Sayari via Century Longteng](https://graph.sayari.com/resource/entity/CIaZZC3k1x5vuIHpIE-48g) |
| `huang_yu` | Huang Yu (黄瑜) | CN | person | — | (pull ID) | Reportedly Huang Le's sister. Took Huang Le's Longteng stake in 2017 and held a majority until Jan 2026; former chairman of Shuoyao. Not charged. | [RFI/bannedbook](https://www.bannedbook.org/bnews/taiwannews/20261113/2380662.html); [Sayari Shuoyao](https://graph.sayari.com/resource/entity/6Pr8yRdrOHr7K9y1PlNxGQ) |
| `kang_wei` | Kang Wei (康伟) | CN | person | — | — | President of the YRD Project; chairman of Shanghai Hexi Investment, which funds it. WSJ (anonymous sourcing) links a Singapore defendant to him. Not charged. | [Post Guam](https://www.postguam.com/news/world/nvidia-blackwell-tech-used-at-china-site-tied-to-alice-huang/article_4c98edf3-1830-4240-b8ce-1548ad7da6c6.html); [RFI](https://www.bannedbook.org/bnews/taiwannews/20261113/2380662.html) |
| `hexi_inv` | Shanghai Hexi Investment Mgmt (上海和熙投资管理) | CN | parent | — | OD4b3WslVQkhNl0VvSEPaA | PE firm that funds the data centre and Huang Le's former employer. Sayari shows a path to it from the Longteng group. | [Sayari](https://graph.sayari.com/resource/entity/OD4b3WslVQkhNl0VvSEPaA) |
| `sh_innov_bank` | Shanghai Innovation Bank | CN | intermediary | — | — | Lender: 96M yuan to Shuoyao and 200M yuan to Longjie against server collateral (Bloomberg). No allegation against it. | [Post Guam](https://www.postguam.com/news/world/nvidia-blackwell-tech-used-at-china-site-tied-to-alice-huang/article_4c98edf3-1830-4240-b8ce-1548ad7da6c6.html) |
| `gigabyte` | Gigabyte Technology | TW | oem | TWSE 2376 | — | Parent of Giga Computing. Built the GB300 rack found in Shanghai; says it was a licensed sample shipped to an unnamed Malaysian customer, and that it did not introduce Huang Le to Jensen Huang. | [TrendForce](https://www.trendforce.com/news/2026/11/30/news-gigabyte-says-shanghai-gb300-rack-was-malaysian-customer-sample-denies-introducing-alice-huang-to-jensen); [Reuters](https://www.reuters.com/world/asia-pacific/taiwans-gigabyte-says-it-did-not-introduce-alice-huang-nvidia-ceo-2026-11-30/) |
| `dell` | Dell Technologies | US | oem | — | — | Sold 22 H800 servers to Aperia that ended up in the Shanghai pledge. Says it cut off Aperia in Feb 2025 over diversion concerns. Not accused. | [Communications Today](https://www.communicationstoday.co.in/firm-linked-to-alice-huang-procured-restricted-nvidia-chips-in-china/) |

The existing "Shanghai Yangtze River Delta data center" node should be relabelled **"Yangtze River Delta Project / 长三角人工智能超算中心 (Shanghai)"**, with the note "designed for up to 800,000 servers per local media; Megaspeed used its rendering in a 2024 investor deck" ([Post Guam](https://www.postguam.com/news/world/nvidia-blackwell-tech-used-at-china-site-tied-to-alice-huang/article_4c98edf3-1830-4240-b8ce-1548ad7da6c6.html)).

### 2c. Singapore Aperia prosecutions

Singapore has charged five people and six companies. **No charge sheet names Megaspeed.** The link to the network rests on Bloomberg's report that Aperia-bought Dell H800 servers ended up at the Longteng-linked Shanghai site ([Malay Mail](https://www.malaymail.com/amp/news/singapore/2026/11/13/fifth-person-faces-41-charges-in-singapores-nvidia-linked-server-probe/243128)).

| id | label | country | group | identifiers | Sayari ID | note | sources |
|---|---|---|---|---|---|---|---|
| `aperia_cloud` | Aperia Cloud Services Pte Ltd | SG | partner | UEN 202334201Z; LEI 8368003M262EPM4P1F88 | grWm2qTREZcpBoaT1vdLWQ | Former Nvidia Cloud Partner (since removed). Bought 22 Dell H800 servers that ended up in a Shanghai pledge (Bloomberg). Aperia denies wrongdoing; its CEO pleaded not guilty. | [Sayari](https://graph.sayari.com/resource/entity/grWm2qTREZcpBoaT1vdLWQ); [Communications Today](https://www.communicationstoday.co.in/firm-linked-to-alice-huang-procured-restricted-nvidia-chips-in-china/) |
| `aperia_ii` | Aperia Cloud Services (II) Pte Ltd | SG | intermediary | UEN 202337616N | kGGgvhKmAHSZ94nn_jhFGQ | Charged in Singapore with false representation; trial pending. | [Sayari](https://graph.sayari.com/resource/entity/kGGgvhKmAHSZ94nn_jhFGQ); [Malay Mail](https://www.malaymail.com/amp/news/singapore/2026/11/13/fifth-person-faces-41-charges-in-singapores-nvidia-linked-server-probe/243128) |
| `aperia_intl` | Aperia International Pte Ltd | SG | intermediary | (pull UEN) | — | Charged with false representation. Sold 917 servers in 41 transactions (May 2024–Feb 2025) to firms tied to Shi Bingzhe. Denies wrongdoing. | [The Online Citizen](https://news.theonlinecitizen.com/2026/11/13/fifth-person-charged-in-singapore-probe-into-alleged-nvidia-server-fraud) |
| `superphi` | Superphi Pte Ltd | SG | shell | — | — | Charged Nov 2026 (6 CDSA counts). Director: Shi Bingzhe. | [AsiaOne](https://www.asiaone.com/singapore/shi-bingzhe-superphi-nvidia-chips-fraud-) |
| `nj_global` | NJ Global Financial Pte Ltd | SG | shell | — | — | Charged Nov 2026 (35 CDSA counts). COO: Shi Bingzhe. | [AsiaOne](https://www.asiaone.com/singapore/shi-bingzhe-superphi-nvidia-chips-fraud-) |
| `shi_bingzhe` | Shi Bingzhe | CN (in SG) | person | age 34 | — | Charged 12/13 Nov 2026 with 41 counts of acquiring benefits of criminal conduct. Bail S$300k; next hearing 4 Jan 2027. Presumed innocent. | [The Online Citizen](https://news.theonlinecitizen.com/2026/11/13/fifth-person-charged-in-singapore-probe-into-alleged-nvidia-server-fraud) |

A-Speed Infotech, Luxuriate Your Life and the four other individuals charged (Aaron Woon Guo Jie, Alan Wei Zhaolun, Jenny Lim, Li Ming) can go in one "Singapore Aperia case" table rather than as separate nodes.

### 2d. Supplier, partner and RiCloud-layer nodes

| id | label | country | group | identifiers | Sayari ID | note | sources |
|---|---|---|---|---|---|---|---|
| `kaytus` | Kaytus Systems Pte Ltd | SG | oem | UEN 202237717R | q158R1cgWtlBAwff5ewTKw | Server maker spun out of Inspur; appears in Sayari as a Speedmatrix supplier (no count pulled). Not listed. | [Sayari](https://graph.sayari.com/resource/entity/q158R1cgWtlBAwff5ewTKw); [GPUSmith](https://gpusmith.com/articles/en/kaytus-inspur-aivres-entity-list) |
| `xiamen_yuanchou` | Xiamen Yuanchou Intelligent | CN | oem | — | 6iQfmoYweZee137YJkw4UQ | 110 shipment records of complete servers (HS 847150) to Speedmatrix. No allegation. | Sayari trade |
| `h3c` | H3C Technologies | CN | oem | — | 9KViECJu7rCSg7ZNIYDtmg | 80 records of networking gear (HS 851762) to Speedmatrix. No allegation. | Sayari trade |
| `aolani` | Aolani Cloud Sdn Bhd | MY | partner | — | d2Eq0U_-bvicAjYkNLRPwA | Named by NYT, with Megaspeed, as a Malaysian recipient of Aivres exports that serves Alibaba/ByteDance; 8 Aivres records in Sayari. Not listed or charged. | [CBS/NYT](https://www.cbsnews.com/news/nvidia-china-ai-chips-computing-sales/); Sayari |
| `agcc` | Agencia Comercial Spirits Ltd | TW | partner | NASDAQ: AGCC | — | Taichung whisky importer. Signed a nonbinding $120M LOI for ~300 B300 servers from RiCloud AI. Not accused. | [SEC 6-K](https://www.sec.gov/Archives/edgar/data/2060016/000121390026015831/ea0277008-6k_agencia.htm); [CBS](https://www.cbsnews.com/news/nvidia-china-ai-chips-computing-sales/) |
| `cong_yu` | Cong Yu | CN | person | — | — | Yuxing CEO; holds 29.80% via a controlled corporation; PLA Command College degree (CBS). Not accused. | [HKEX 2025 AR](https://www.hkexnews.hk/listedco/listconews/gem/2026/0422/2026042200921.pdf); [CBS](https://www.cbsnews.com/news/nvidia-china-ai-chips-computing-sales/) |
| `li_qiang` | Li Qiang | CN | person | — | — | Yuxing chairman; former Global Switch chair. CBS implies he is AGCC's chairman too, but no AGCC filing reviewed confirms it. | [HKEX](https://www.hkexnews.hk/listedco/listconews/gem/2026/0422/2026042200921.pdf); [CBS](https://www.cbsnews.com/news/nvidia-china-ai-chips-computing-sales/) |
| `ricloud_corp` | RiCloud Corp. | US-CA | subsidiary | CA corp. 04001731 | QDYUBavZLNfN3j8Pw-Gvaw | Listed among Yuxing's principal subsidiaries (HKEX). Distinct from RiCloud AI Inc. (CA B20250369450, CEO Yan He). | [Sayari](https://graph.sayari.com/resource/entity/QDYUBavZLNfN3j8Pw-Gvaw); [HKEX](https://www.hkexnews.hk/listedco/listconews/gem/2026/0422/2026042200921.pdf) |

Add identifiers to the existing RiCloud AI node: California SOS B20250369450, registered 4 Nov 2025, 6580 Via Del Oro, San Jose, CEO Yan He ([Sayari](https://graph.sayari.com/resource/entity/DfQlFWeEXzZxi5FlEDIkRQ)). Add to the existing Swiftdata node: UEN 202343345K, incorporated 31 Oct 2023, and the April 2026 move to a Midview City unit that the Straits Times found occupied by an interior-design firm ([Business Times/ST](https://www.businesstimes.com.sg/companies-markets/swiftdata-owner-nvidia-linked-megaspeed-lists-address-occupied-interior-design-firm)). Add to the existing Speedmatrix node: reg. 202401005674, incorporated 7 Feb 2024, assets of ~RM8.8bn at end-2024, and MITI's 13 Nov statement that it "has never been cleared" ([Korea Times/AFP](https://www.koreatimes.co.kr/world/20261113/malaysia-probes-megaspeed-subsidiary-over-possible-ai-chip-diversion)).

---

## 3. New edges: ownership is registry-grade, the China leg is press-only

The edge list shows an uneven evidence base. Ownership inside the Megaspeed group, and the trade flows into Malaysia, are registry- or customs-grade. **Every link that reaches mainland China, and Apex's financing role, rests on press reporting.** No record found shows goods moving from a Megaspeed entity to a Chinese end user. The site should use visual weight to make that gap obvious rather than hide it.

### 3a. Registry edges

| from | to | evidence | label | source |
|---|---|---|---|---|
| tan_yong_pong | swiftdata | registry | director + 100% shareholder | [Sayari](https://graph.sayari.com/resource/entity/suMpm_3sU-j4OqC5_21HYA) |
| swiftdata | megaspeed_sg | registry | owns 100% (10M shares), since late 2023 | [Sayari](https://graph.sayari.com/resource/entity/FN6-5HO_izVKgXRmQfy1jg) |
| 7road_hk | megaspeed_sg | registry | former 100% shareholder | [Sayari](https://graph.sayari.com/resource/entity/FN6-5HO_izVKgXRmQfy1jg) |
| megaspeed_sg | speedmatrix | registry | owns 100% | [Sayari](https://graph.sayari.com/resource/entity/mT36ZKxU6CJ3k_iSvPbE7g) |
| megaspeed_sg | megaspeed_my | registry | owns 100% | [Sayari](https://graph.sayari.com/resource/entity/URvHx-DKHorck1VqtP1WTg) |
| megaspeed_sg | megaspeed_au | registry | owns 100% | [Sayari](https://graph.sayari.com/resource/entity/9N2Dh4EYOE2zTmNTiWU5Dg) |
| speedmatrix / megaspeed_sg | msfusion | registry | former 100% shareholder (dashed) | [Sayari](https://graph.sayari.com/resource/entity/iIGaqak0QygB_eecCv2FTQ) |
| wfct_cayman | msfusion | registry | owns 100% (current) | [Sayari](https://graph.sayari.com/resource/entity/iIGaqak0QygB_eecCv2FTQ) |
| cloud_intel_cayman | apex | registry | owns 100% / immediate holding co. | [Sayari](https://graph.sayari.com/resource/entity/kgOzK8ClxChEhBBegmWmcQ) |
| tan_yong_pong | megaspeed_sg; speedmatrix | registry | director | [Sayari](https://graph.sayari.com/resource/entity/UgBjqNy6EV40_Aq5bF6rng) |
| tan_yong_pong | msfusion | registry | former director | [Sayari](https://graph.sayari.com/resource/entity/iIGaqak0QygB_eecCv2FTQ) |
| tan_yong_pong | monster_inv | registry | director + 100% shareholder | [Sayari](https://graph.sayari.com/resource/entity/HRXwmW686FKTYoyvrpdB4Q) |
| el_regina | msfusion; megaspeed_my | registry | director (shared) | [Sayari](https://graph.sayari.com/resource/entity/8DzR42jvMqPX6VOxhF2bug) |
| kang_kai | megaspeed_my; megaspeed_au | registry | director (two unmerged nodes) | [Sayari](https://graph.sayari.com/resource/entity/k5QS4OL7gu9HO0uOSh9mQA) |
| huang_le | longteng_group | registry | 99% / chairman (historical; press says transferred 2017) | [Sayari](https://graph.sayari.com/resource/entity/kJYBZY8uLEttQCKUYU93pA) |
| huang_yu | longteng_group | registry | former 51% holder / director | [Sayari](https://graph.sayari.com/resource/entity/kJYBZY8uLEttQCKUYU93pA) |
| huang_yu | shuoyao | registry | former chairman | [Sayari](https://graph.sayari.com/resource/entity/6Pr8yRdrOHr7K9y1PlNxGQ) |
| longteng_group | shuoyao | registry | indirect shareholder via 上海硕赢骏 partnership | [Sayari](https://graph.sayari.com/resource/entity/6Pr8yRdrOHr7K9y1PlNxGQ) |
| century_longteng | shuoyao | registry | owns 8.71% | [Sayari](https://graph.sayari.com/resource/entity/CIaZZC3k1x5vuIHpIE-48g) |
| century_huatong | century_longteng | registry | owns 100% | [Sayari](https://graph.sayari.com/resource/entity/CIaZZC3k1x5vuIHpIE-48g) |
| nexpower_jp | beihai_ruibo | registry | upstream owner (via 上海星穹和创) | [Sayari](https://graph.sayari.com/resource/entity/tVRtDfgm3Fq8rcGe5IfIXg) |
| beihai_ruibo | kezhan | registry | owns 83.3333% | [Sayari](https://graph.sayari.com/resource/entity/iorEBBwVFX6tIxYfNxUJpQ) |
| xinla | kezhan | registry | owns 16.6667% | [Sayari](https://graph.sayari.com/resource/entity/iorEBBwVFX6tIxYfNxUJpQ) |
| longteng_group | hexi_inv | registry | ownership path | [Sayari](https://graph.sayari.com/resource/entity/OD4b3WslVQkhNl0VvSEPaA) |
| cong_yu | yuxing | registry (HKEX filing) | 29.80% via controlled corp.; CEO | [HKEX](https://www.hkexnews.hk/listedco/listconews/gem/2026/0422/2026042200921.pdf) |
| li_qiang | yuxing | registry (HKEX filing) | chairman; 0.19% | [HKEX](https://www.hkexnews.hk/listedco/listconews/gem/2026/0422/2026042200921.pdf) |
| yuxing | ricloud_corp | registry (HKEX filing) | principal subsidiary | [HKEX](https://www.hkexnews.hk/listedco/listconews/gem/2026/0422/2026042200921.pdf) |
| ricloud_ai | agcc | registry (SEC 6-K) | nonbinding LOI: ~300 B300 servers, ~$120M | [SEC](https://www.sec.gov/Archives/edgar/data/2060016/000121390026015831/ea0277008-6k_agencia.htm) |
| crescendo | msfusion | registry (Bursa filing) | land SPA RM263.21m, Kota Tinggi | [EdgeProp](https://www.edgeprop.my/content/1917373/crescendo-receives-balance-payment-rm263m-johor-data-centre-land-sale) |

HKEX, SEC and Bursa filings are mapped to "registry" because they are official disclosures. If the site wants to keep "registry" strictly for company registers, add a fifth type, "filing".

### 3b. List edges

The BIS node should get one list edge to each of: msfusion, megaspeed_my ("Pt Megaspeed International"), speedmatrix, apex, megaspeed_sg, swiftdata and megaspeed_th. Label each "Entity List, eff. 23 Nov 2026 (91 FR 76150)" and source it to [govinfo](https://www.govinfo.gov/content/pkg/FR-2026-11-25/html/2026-23999.htm). **Remove any list edge to PT Megaspeed International Indonesia.** Also add Inspur → BIS ("Entity List, Mar 2023; six more Inspur subsidiaries Mar 2025"). Aivres itself is **not** listed ([Asia Times](https://asiatimes.com/2026/09/nvidia-chip-export-loophole-clouds-us-china-ai-summit-talks/)).

### 3c. Trade edges

All trade edges come from Sayari records dated Jan 2025–Feb 2026 (Malaysia and South Korea customs). They show goods **arriving in Malaysia**, not onward movement to China.

| from | to | evidence | label | source |
|---|---|---|---|---|
| aivres | speedmatrix | trade | 1,422 records (two name variants); incl. NVL72 NVLink switch trays, Dec 2025 | Sayari [AyIzh…](https://graph.sayari.com/resource/entity/AyIzhROGRdxVhVGRWL0WnQ) |
| aivres | aolani | trade | 8 records, latest 14 Oct 2025 | Sayari |
| giga_computing | speedmatrix | trade | 181 records, incl. H200 GPU modules (some RMA), latest Feb 2026 | Sayari [uS70F…](https://graph.sayari.com/resource/entity/uS70FSscYjnSmIHjz_I0rA) |
| megaspeed_sg | speedmatrix | trade | 50 records | Sayari |
| xiamen_yuanchou | speedmatrix | trade | 110 records, servers HS 847150 | Sayari |
| h3c | speedmatrix | trade | 80 records, networking HS 851762 | Sayari |
| kaytus | speedmatrix | trade | supplier (count not pulled) | Sayari |
| vfo_intl | speedmatrix | trade | 10 records, latest 6 Jun 2025 | Sayari |
| speedmatrix | megaspeed_th | trade | outbound shipments | Sayari |
| speedmatrix | nvidia (NVIDIA International Inc) | trade | outbound, likely returns | Sayari [iJawl…](https://graph.sayari.com/resource/entity/iJawlPiLiOXM3i57Q5wQpw) |
| giga_computing ↔ pt_megaspeed_id | — | trade | bidirectional; PT Indonesia 256 in / 57 out overall | Sayari |
| vfo_intl ↔ pt_megaspeed_id | — | trade | bidirectional | Sayari |
| pt_megaspeed_id | megaspeed_sg | trade | shipments | Sayari |

### 3d. Reported edges

| from | to | evidence | label | source |
|---|---|---|---|---|
| alibaba | apex | reported | reported ultimate parent | [Business Times](https://www.businesstimes.com.sg/companies-markets/telcos-media-tech/us-blacklists-alibaba-owned-company-setback-ai-ambitions) |
| apex | speedmatrix | reported (citing SSM) | security interest over IT equipment/IP, 18 Jun 2024, unsatisfied as of 11 Nov 2026 | [Business Times](https://www.businesstimes.com.sg/companies-markets/telcos-media-tech/alibaba-megaspeed-financing-link-traced-singapore-malaysia-units-amid-nvidia-chip-scrutiny) |
| apex | megaspeed_sg | reported | ~US$4.2bn prepayments for SE Asian compute (Reuters) | [Independent/Reuters](https://www.the-independent.com/asia/china/profile-megaspeed-ai-nvidia-scandal-b3091114.html) |
| megaspeed_sg | megaspeed_th | reported (filings) | 99.99% owned | [Business Times](https://www.businesstimes.com.sg/companies-markets/telcos-media-tech/alibaba-megaspeed-financing-link-traced-singapore-malaysia-units-amid-nvidia-chip-scrutiny) |
| megaspeed_sg | pt_megaspeed_id | reported (filings) | 99% owned | same |
| huang_le | megaspeed_sg | reported | controlling shareholder from Mar 2023 (C4ADS); shares to Swiftdata late 2023 for US$10M; "may have retained practical control" (C4ADS) | [C4ADS PDF](https://c4ads.org/wp-content/uploads/2026/09/Covert-Compute-C4ADS.pdf); [Kathmandu Post](https://kathmandupost.com/world/2026/11/16/megaspeed-says-alice-huang-left-the-company-in-august-2025) |
| huang_le | vfo_intl | reported | her HK company (HK01) | [HK01](https://global.hk01.com/01%E4%BE%A6%E6%9F%A5/60410841/) |
| huang_le | nexpower_jp | reported | controls it (Caixin, single source) | [Post Guam](https://www.postguam.com/news/world/nvidia-blackwell-tech-used-at-china-site-tied-to-alice-huang/article_4c98edf3-1830-4240-b8ce-1548ad7da6c6.html) |
| huang_le | hexi_inv | reported | former employee | [RFI](https://www.bannedbook.org/bnews/taiwannews/20261113/2380662.html) |
| 7road (group) | xinla | reported | 7Road unit bought from Huang in 2019 holds 16.7% of Kezhan | [Post Guam](https://www.postguam.com/news/world/nvidia-blackwell-tech-used-at-china-site-tied-to-alice-huang/article_4c98edf3-1830-4240-b8ce-1548ad7da6c6.html) |
| kang_wei | yrd_project; hexi_inv | reported | project president; Hexi chairman | [Post Guam](https://www.postguam.com/news/world/nvidia-blackwell-tech-used-at-china-site-tied-to-alice-huang/article_4c98edf3-1830-4240-b8ce-1548ad7da6c6.html); [RFI](https://www.bannedbook.org/bnews/taiwannews/20261113/2380662.html) |
| shuoyao | yrd_project | reported | GB300 NVL72 rack pledged for 96M-yuan loan | [Post Guam](https://www.postguam.com/news/world/nvidia-blackwell-tech-used-at-china-site-tied-to-alice-huang/article_4c98edf3-1830-4240-b8ce-1548ad7da6c6.html) |
| kezhan | yrd_project | reported | GB200 + 32 H200 servers listed for 90M-yuan lease loan | same |
| longjie_yaoteng | yrd_project | reported | 193 servers (¥485M) pledged Jan 2025; 200M-yuan loan vs Hopper servers | [RFI](https://www.bannedbook.org/bnews/taiwannews/20261113/2380662.html); [Seoul Econ. Daily](https://en.sedaily.com/world/2026/11/29/nvidia-blackwell-servers-pledged-as-loan-collateral-in-china) |
| longteng_group | longjie_yaoteng | reported | parent | [Communications Today](https://www.communicationstoday.co.in/firm-linked-to-alice-huang-procured-restricted-nvidia-chips-in-china/) |
| shuoyao | megaspeed_sg | reported | self-described "service provider… ordinary commercial cooperation" | [Post Guam](https://www.postguam.com/news/world/nvidia-blackwell-tech-used-at-china-site-tied-to-alice-huang/article_4c98edf3-1830-4240-b8ce-1548ad7da6c6.html) |
| megaspeed_sg | yrd_project | reported | used project rendering in 2024 investor deck; Bloomberg: no evidence Megaspeed diverted hardware there | same |
| (Malaysia) | kezhan | reported (trade data via Bloomberg) | $11M air shipment, May 2025, "storage chassis", HS 847150 | same |
| gigabyte | yrd_project | reported | built the GB300 rack; says it was a licensed sample to a Malaysian customer | [TrendForce](https://www.trendforce.com/news/2026/11/30/news-gigabyte-says-shanghai-gb300-rack-was-malaysian-customer-sample-denies-introducing-alice-huang-to-jensen) |
| dell | aperia_cloud | reported | sold 22 H800 servers; cut off Feb 2025 | [Communications Today](https://www.communicationstoday.co.in/firm-linked-to-alice-huang-procured-restricted-nvidia-chips-in-china/) |
| aperia_cloud | yrd_project | reported | its Dell H800 servers ended up in Longteng pledge | same |
| supermicro | yrd_project | reported | 52 servers in pledge; **Supermicro denies any link** | [RFI](https://www.bannedbook.org/bnews/taiwannews/20261113/2380662.html) |
| aperia_intl | superphi; nj_global | reported (SPF charges) | 917 servers in 41 transactions, May 2024–Feb 2025 | [The Online Citizen](https://news.theonlinecitizen.com/2026/11/13/fifth-person-charged-in-singapore-probe-into-alleged-nvidia-server-fraud) |
| shi_bingzhe | superphi; nj_global | reported | director; COO | same |
| inspur | aivres | reported | ~33% stake (WSJ); renamed from Inspur Systems 1 May 2023 | [Asia Times](https://asiatimes.com/2026/09/nvidia-chip-export-loophole-clouds-us-china-ai-summit-talks/); [GPUSmith](https://gpusmith.com/articles/en/kaytus-inspur-aivres-entity-list) |
| aivres | megaspeed_sg; aolani | reported | ≥$5.6B of exports to SE Asia Apr 2024–Feb 2026, ~$3B Blackwell (NYT) | [CBS/NYT](https://www.cbsnews.com/news/nvidia-china-ai-chips-computing-sales/) |
| nvidia | megaspeed_sg | reported (DOJ statement) | Cloud Partner from Nov 2023; on "no sell" list June 2025 | [DOJ](https://www.justice.gov/opa/pr/joint-statement-department-commerce-and-department-justice-megaspeed-investigation); [Euronext/Reuters](https://live.euronext.com/en/financial-news/what-we-know-about-megaspeed-singapore-based-customer-nvidia) |
| nvidia | ricloud_ai | reported | US "preferred partner" within ~10 weeks of incorporation | [CBS](https://www.cbsnews.com/news/nvidia-china-ai-chips-computing-sales/); [Nvidia marketplace](https://marketplace.nvidia.com/en-us/enterprise/partners/ricloud-ai-inc/) |
| speedmatrix | msfusion | reported | lawsuit against MSFusion and its shareholders (The Edge) | [Mingtiandi](https://www.mingtiandi.com/real-estate/data-centres/damac-digital-dumps-johor-data-centre-project-forfeits-deposit-on-49m-site) |

---

## 4. Merged timeline: 50 dated entries from Oct 2022 to Oct 2027

The merged timeline resolves the date conflicts flagged in section 1. It also adds the Malaysian and Singapore enforcement steps that the site's US-centred chronology leaves out. "P" means primary (official document opened); "S" means secondary. Dates after 30 Nov 2026 are scheduled, not confirmed outcomes.

| Date | Event | Source | P/S |
|---|---|---|---|
| Oct 2022 | US license requirement for advanced AI chips to the PRC | [DOJ MDFL](https://www.justice.gov/usao-mdfl/pr/us-citizens-and-chinese-nationals-arrested-exporting-artificial-intelligence) | P |
| Oct 2022–Jul 2025 | Alleged ALX Solutions exports to China (Geng & Yang case) | [DOJ](https://www.justice.gov/opa/pr/two-chinese-nationals-arrested-complaint-alleging-they-illegally-shipped-china-sensitive) | P |
| Mar 2023 | Inspur Group added to the Entity List; 7Road International Pte Ltd renamed Megaspeed; Huang Le becomes controlling shareholder (C4ADS) | [Asia Times](https://asiatimes.com/2026/09/nvidia-chip-export-loophole-clouds-us-china-ai-summit-talks/); [Euronext/Reuters](https://live.euronext.com/en/financial-news/what-we-know-about-megaspeed-singapore-based-customer-nvidia); [C4ADS](https://c4ads.org/wp-content/uploads/2026/09/Covert-Compute-C4ADS.pdf) | S |
| 1 May 2023 | Inspur Systems, Inc. renamed Aivres Systems, Inc. (per HPE complaint) | [GPUSmith](https://gpusmith.com/articles/en/kaytus-inspur-aivres-entity-list) | S |
| 19 Jul 2023 | Apex Enterprise Solutions (Singapore) incorporated | [Sayari](https://graph.sayari.com/resource/entity/kgOzK8ClxChEhBBegmWmcQ) | P (registry) |
| Oct 2023 | BIS controls extended to A800/H800 | [Epoch AI](https://epoch.ai/data-insights/malaysia-china-chip-smuggling) | S |
| 31 Oct 2023 | Swiftdata incorporated; Tan Yong Pong becomes director | [Sayari](https://graph.sayari.com/resource/entity/suMpm_3sU-j4OqC5_21HYA); [Euronext/Reuters](https://live.euronext.com/en/financial-news/what-we-know-about-megaspeed-singapore-based-customer-nvidia) | P (registry) |
| ~10 Nov 2023 | All 10M Megaspeed shares move from Huang Le to Swiftdata (US$10M, within 30 days); Tan installed as Megaspeed director; Huang ends ~8-month tenure as MD | [C4ADS](https://c4ads.org/wp-content/uploads/2026/09/Covert-Compute-C4ADS.pdf); [Euronext/Reuters](https://live.euronext.com/en/financial-news/what-we-know-about-megaspeed-singapore-based-customer-nvidia) | S |
| Nov 2023 | Megaspeed becomes an Nvidia Cloud Partner | [Euronext/Reuters](https://live.euronext.com/en/financial-news/what-we-know-about-megaspeed-singapore-based-customer-nvidia) | S |
| 7 Feb 2024 | Speedmatrix Sdn Bhd incorporated (MY) | [Sayari](https://graph.sayari.com/resource/entity/mT36ZKxU6CJ3k_iSvPbE7g) | P (registry) |
| Feb 2024 | 7Road unit takes 16.7% of Shanghai Kezhan; Kezhan and Shuoyao add "imports and exports" to their business scope | [Post Guam](https://www.postguam.com/news/world/nvidia-blackwell-tech-used-at-china-site-tied-to-alice-huang/article_4c98edf3-1830-4240-b8ce-1548ad7da6c6.html) | S |
| 7 Mar 2024 | MSFusion Sdn Bhd incorporated | [Sayari](https://graph.sayari.com/resource/entity/iIGaqak0QygB_eecCv2FTQ) | P (registry) |
| Apr 2024 | Start of the Malaysia→China high-value server window (Epoch) | [Epoch AI](https://epoch.ai/data-insights/malaysia-china-chip-smuggling) | S |
| 18 Jun 2024 | Speedmatrix grants Apex a security interest over IT equipment and IP (SSM charge) | [Business Times](https://www.businesstimes.com.sg/companies-markets/telcos-media-tech/alibaba-megaspeed-financing-link-traced-singapore-malaysia-units-amid-nvidia-chip-scrutiny) | S |
| 3 Jul 2024 | Megaspeed International Sdn Bhd incorporated | [Sayari](https://graph.sayari.com/resource/entity/URvHx-DKHorck1VqtP1WTg) | P (registry) |
| 2024 | Commerce opens Megaspeed investigation; Megaspeed assets go from US$33m to US$3bn | [DOJ](https://www.justice.gov/opa/pr/joint-statement-department-commerce-and-department-justice-megaspeed-investigation); [Euronext/Reuters](https://live.euronext.com/en/financial-news/what-we-know-about-megaspeed-singapore-based-customer-nvidia) | P / S |
| 4 Dec 2024 | Megaspeed Australia incorporated | [Sayari](https://graph.sayari.com/resource/entity/9N2Dh4EYOE2zTmNTiWU5Dg) | P (registry) |
| Jan 2025 | Longteng subsidiary pledges 193 servers (¥485M) at the Shanghai YRD site | [RFI](https://www.bannedbook.org/bnews/taiwannews/20261113/2380662.html) | S |
| Feb 2025 | Dell cuts off Aperia International; Singapore arrests Aperia's CEO; first Singapore charges (27 Feb) | [Communications Today](https://www.communicationstoday.co.in/firm-linked-to-alice-huang-procured-restricted-nvidia-chips-in-china/); [CST CS-008](https://chipsmugglingtracker.org/cases/CS-008) | S |
| Mar 2025 | BIS lists six more Inspur subsidiaries; Aivres not named | [Asia Times](https://asiatimes.com/2026/09/nvidia-chip-export-loophole-clouds-us-china-ai-summit-talks/) | S |
| Apr 2025 | H20 license requirement; Malaysian police begin investigating | [howpremium](https://howpremium.com/nvidia-and-amds-reported-15-china-ai-chip-revenue-arrangement-what-was-agreed-and-what-wasnt); [AI Chat Daily](https://www.aichatdaily.com/ai-security/malaysia-police-probed-nvidia-ai-chip-diversion-claims) | S |
| Late Apr–mid May 2025 | At least ~$510M of servers allegedly diverted to China (SDNY indictment) | [DOJ](https://www.justice.gov/opa/pr/three-charged-conspiring-unlawfully-divert-cutting-edge-us-artificial-intelligence) | P |
| May 2025 | Commerce requests Nvidia's Megaspeed records; Kezhan receives $11M Malaysia→Shanghai air shipment | [DOJ](https://www.justice.gov/opa/pr/joint-statement-department-commerce-and-department-justice-megaspeed-investigation); [Post Guam](https://www.postguam.com/news/world/nvidia-blackwell-tech-used-at-china-site-tied-to-alice-huang/article_4c98edf3-1830-4240-b8ce-1548ad7da6c6.html) | P / S |
| Jun 2025 | Nvidia puts Megaspeed on its "no sell" list; BIS and Singapore police carry out an end-use check and interview Huang Le | [DOJ](https://www.justice.gov/opa/pr/joint-statement-department-commerce-and-department-justice-megaspeed-investigation) | P |
| 14 Jul 2025 | Malaysia MITI requires a Strategic Trade Permit to export, transship or transit US-origin AI chips | [MITI](https://www.miti.gov.my/miti/resources/Media%20Release/%5BFINAL%5D_MITI_Press_Stmt_Malaysia_Regulates_Trade_of_US_AI_Chips_2025-07-14.pdf) | P |
| Aug 2025 | Reported 15% Nvidia/AMD China revenue-share arrangement; MSFusion signs Kota Tinggi land SPA | [Upstox/FT](https://upstox.com/news/business-news/latest-updates/nvidia-amd-agree-to-give-us-govt-15-of-china-ai-chip-sales-revenue-in-quid-pro-quo/article-179507); [EdgeProp](https://www.edgeprop.my/content/1917373/crescendo-receives-balance-payment-rm263m-johor-data-centre-land-sale) | S |
| 30 Aug 2025 | Huang Le "officially left" Megaspeed (company statement) | [Kathmandu Post](https://kathmandupost.com/world/2026/11/16/megaspeed-says-alice-huang-left-the-company-in-august-2025) | S |
| 29/30 Sep 2025 | BIS Affiliates (50%) interim final rule | [Botminds](https://www.botminds.ai/solutions/sanctions-ownership-and-control/bis-affiliates-rule-suspended) | S |
| 9 Oct 2025 | NYT reports ~$2B of Megaspeed Nvidia purchases under US investigation | [Applescoop](https://applescoop.org/story/megaspeed-entity-list-commerce-blacklist-nvidia-timeline) | S |
| 10 Oct 2025 | Hsu and Hao Global plead guilty (S.D. Tex.) | [DOJ](https://www.justice.gov/opa/pr/us-authorities-shut-down-major-china-linked-ai-tech-smuggling-network) | P |
| 10 Nov 2025 | Affiliates rule suspended for one year | [Dechert](https://www.dechert.com/knowledge/onpoint/2026/10/bis-affiliates-rule--november-10-reimposition-remains-scheduled-.html) | S |
| 20 Nov 2025 | Janford Realtor case announced (M.D. Fla.) | [DOJ](https://www.justice.gov/usao-mdfl/pr/us-citizens-and-chinese-nationals-arrested-exporting-artificial-intelligence) | P |
| 8 Dec 2025 | Operation Gatekeeper unsealed (Hsu, Gong, Yuan) | [DOJ](https://www.justice.gov/opa/pr/us-authorities-shut-down-major-china-linked-ai-tech-smuggling-network) | P |
| 15 Jan 2026 | H200-class exports to China move to case-by-case review (91 FR 1684) | [The Frontier](https://www.thefrontier.dev/articles/bis-h200-case-by-case-china) | S |
| 19 Mar 2026 | SDNY indictment of Liaw, Chang and Sun unsealed | [DOJ](https://www.justice.gov/opa/pr/three-charged-conspiring-unlawfully-divert-cutting-edge-us-artificial-intelligence); [CST CS-004](https://chipsmugglingtracker.org/cases/CS-004) | P / S (date) |
| 13 May 2026 | Culper Research short report on Nvidia/Megaspeed (interested source) | [Quantral](https://quantral.com/blog/culper-research-nvidia-short) | S |
| 24 Aug 2026 | Taiwan indicts nine people in the Keelung B300 case | [CST CS-007](https://chipsmugglingtracker.org/cases/CS-007) | S |
| 6 Sep 2026 | NYT: Aivres exported ≥$5.6B to SE Asia, incl. ~$3B Blackwell | [CBS/NYT](https://www.cbsnews.com/news/nvidia-china-ai-chips-computing-sales/) | S |
| 9 Sep 2026 | C4ADS publishes "Covert Compute" | [C4ADS](https://c4ads.org/reports/covert-compute) | P (NGO) |
| 17 Sep 2026 | Epoch AI publishes the Malaysia–China mirror-trade analysis | [Epoch AI](https://epoch.ai/data-insights/malaysia-china-chip-smuggling) | P (research) |
| 22 Sep 2026 | Ho (Janford) sentenced to 57 months | [CST CS-002](https://chipsmugglingtracker.org/cases/CS-002) | S |
| 29 Sep / 1 Oct 2026 | Lui (Earthmade) indicted / arrested | [DOJ](https://www.justice.gov/opa/pr/california-man-arrested-smuggling-more-300-million-export-controlled-computer-servers-china) | P |
| 8 Oct 2026 | Sun pleads guilty (SDNY) | [CST CS-004](https://chipsmugglingtracker.org/cases/CS-004) | S |
| 29 Oct 2026 | NYT reports US authorities concluded Huang Le is a Chinese intelligence asset; China calls this "groundless" | [The Online Citizen](https://news.theonlinecitizen.com/2026/11/24/us-adds-singapore-based-megaspeed-to-trade-blacklist-amid-nvidia-spy-scandal-over-ex-shareholder-alice-huang) | S |
| 8 Nov 2026 | Jensen Huang's staff email; board opens independent investigation | [NVIDIA](https://nvidianews.nvidia.com/news/a-message-to-our-company); [NVIDIA board](https://nvidianews.nvidia.com/news/statement-from-nvidia-board-of-directors) | P |
| 9 Nov 2026 | BIS extends Affiliates-rule suspension to 10 Jan 2027 (FR 2026-22793) | [GT&S Law](https://www.globaltradeandsanctionslaw.com/bis-extends-suspension-affiliates-rule-january-2027) | S |
| 10 Nov 2026 | Independent directors retain Joon Kim (Wachtell) | [NVIDIA](https://nvidianews.nvidia.com/news/statement-from-the-independent-members-of-the-nvidia-board) | P |
| 11 / 12 Nov 2026 | Resignation accepted / announced; Kress interim CEO | [NVIDIA](https://nvidianews.nvidia.com/news/nvidia-announces-ceo-transition) | P |
| 12 Nov 2026 | Tan Yong Pong statement: Megaspeed takes compliance "extremely seriously" | [Business Times](https://www.businesstimes.com.sg/singapore/megaspeed-has-hired-us-law-firm-review-export-control-compliance-says-singaporean-director) | S |
| 12/13 Nov 2026 | Singapore charges Shi Bingzhe, Superphi and NJ Global | [The Online Citizen](https://news.theonlinecitizen.com/2026/11/13/fifth-person-charged-in-singapore-probe-into-alleged-nvidia-server-fraud) | S |
| 13 Nov 2026 | Malaysia MITI says Speedmatrix is under investigation and "has never been cleared"; Bloomberg's first Shanghai data-centre story | [Korea Times/AFP](https://www.koreatimes.co.kr/world/20261113/malaysia-probes-megaspeed-subsidiary-over-possible-ai-chip-diversion); [Bloomberg](https://www.bloomberg.com/news/articles/2026-11-13/banned-nvidia-chips-installed-at-china-data-center-linked-to-alice-huang) | S |
| 16–18 Nov 2026 | DOJ/Commerce joint statement: DOJ leads the criminal Megaspeed probe | [DOJ](https://www.justice.gov/opa/pr/joint-statement-department-commerce-and-department-justice-megaspeed-investigation) | P |
| 17 Nov 2026 | Nvidia forms a National Security and Export Control Oversight Committee; Q3 FY27 results guide zero China data-centre compute | [NVIDIA](https://nvidianews.nvidia.com/news/nvidia-board-of-directors-establishes-national-security-and-export-control-oversight-committee); [SEC](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27pr.htm) | P |
| 19 Nov 2026 | Remote-access IFR published; license requirement for ID/MY/SG/TH/BR; AI Diffusion Rule formally rescinded | [Federal Register](https://www.federalregister.gov/documents/2026/11/19/2026-23529/addressing-remote-access-to-advanced-semiconductors) | P |
| 22 / 23 Nov 2026 | Board votes / announces Huang's reinstatement | [NVIDIA](https://nvidianews.nvidia.com/news/nvidia-board-reinstates-jensen-huang-as-president-ceo-and-board-director) | P |
| 23 / 25 Nov 2026 | 7 Megaspeed-linked entities added to the Entity List (effective / published) | [govinfo](https://www.govinfo.gov/content/pkg/FR-2026-11-25/html/2026-23999.htm) | P |
| 27 Nov 2026 | Bloomberg: Gigabyte GB300 NVL72 rack and GB200 server found at the YRD site | [Post Guam/Bloomberg](https://www.postguam.com/news/world/nvidia-blackwell-tech-used-at-china-site-tied-to-alice-huang/article_4c98edf3-1830-4240-b8ce-1548ad7da6c6.html) | S |
| 30 Nov 2026 | Gigabyte: the rack was a licensed sample shipped to a Malaysian customer | [TrendForce](https://www.trendforce.com/news/2026/11/30/news-gigabyte-says-shanghai-gb300-rack-was-malaysian-customer-sample-denies-introducing-alice-huang-to-jensen) | S |
| 1 / 2 / 3 Dec 2026 (scheduled) | Huang House interview; GC Teter interview; Senate Banking hearing with Huang as sole witness | [Yahoo](https://www.yahoo.com/news/politics/articles/congress-going-war-nvidia-235809033.html); [ZeroHedge](https://www.zerohedge.com/ai/jensens-back-and-congress-coming-him) | S |
| 23 Dec 2026 (scheduled) | Entity List in-transit window closes | [The Online Citizen](https://news.theonlinecitizen.com/2026/11/24/us-adds-singapore-based-megaspeed-to-trade-blacklist-amid-nvidia-spy-scandal-over-ex-shareholder-alice-huang) | S |
| 4 / 6 / 10 Jan 2027 (scheduled) | Singapore Aperia hearing; Tampa trial term; Affiliates-rule suspension ends unless extended | [CST](https://chipsmugglingtracker.org/) | S |
| 29 Mar / 26 May / 8 Sep / 5 Oct 2027 (scheduled) | Liaw trial; Hsu sentencing; Sun sentencing; Lui trial | [CST](https://chipsmugglingtracker.org/) | S |

The existing timeline end-date of "3 Dec 2026" should become "3 Dec 2026 (scheduled)". Two gaps remain. The 8-K behind the 22 Nov vote was not opened on sec.gov, and the 19 Mar and 1 Oct DOJ dates rest on secondary sources.

---

## 5. DOJ case cards: two guilty pleas sentenced, three trials in 2027

DOJ and Commerce say "seventeen defendants across six separate investigations" have been charged under the current administration ([DOJ](https://www.justice.gov/opa/pr/joint-statement-department-commerce-and-department-justice-megaspeed-investigation)). Post-charge status comes from chipsmugglingtracker.org, which reads court dockets. Its readings were not checked against PACER, so mark the status lines "per court docket via CST" on the site.

| Case | Court / no. | Defendants | Alleged conduct | Status as of 30 Nov 2026 | Sources |
|---|---|---|---|---|---|
| **Janford Realtor** | M.D. Fla. (Tampa) | Hon Ning "Mathew" Ho; Brian Curtis Raymond; Cham "Tony" Li; Jing "Harry" Chen | Sep 2023–Nov 2025: 400 A100s exported via Malaysia/Thailand; 10 HPE H100 supercomputers and 50 H200s disrupted; >$3.89M of wires from the PRC | **Ho:** pleaded guilty 10 Jul 2026, sentenced to **57 months** on 22 Sep 2026. **Raymond, Li, Chen:** pleaded not guilty; trial term from **6 Jan 2027**; Chen detained | [DOJ](https://www.justice.gov/usao-mdfl/pr/us-citizens-and-chinese-nationals-arrested-exporting-artificial-intelligence); [CST CS-002](https://chipsmugglingtracker.org/cases/CS-002) |
| **Operation Gatekeeper / Hao Global** | S.D. Tex. (Houston), 4:25-mj-718 | Alan Hao Hsu and Hao Global LLC; Fanyue "Tom" Gong; Benlin Yuan | ≥$160M of H100/H200 exported or attempted, Oct 2024–May 2025; >$50M of PRC wires; GPUs relabelled "SANDKYAN" | **Hsu/Hao Global:** pleaded guilty 10 Oct 2025; sentencing reset to **26 May 2027** (deferral pending cooperation). **Gong:** guilty plea 11 May 2026; **time served**. **Yuan:** not guilty; evidence suppressed June 2026; government appeal at the **Fifth Circuit** (26-20384/26-20414); no trial date | [DOJ](https://www.justice.gov/opa/pr/us-authorities-shut-down-major-china-linked-ai-tech-smuggling-network); [CST CS-003](https://chipsmugglingtracker.org/cases/CS-003) |
| **Supermicro-linked (Liaw)** | S.D.N.Y., 26 Cr. 100 (ER) | Yih-Shyan "Wally" Liaw; Ruei-Tsang "Steven" Chang; Ting-Wei "Willy" Sun | "Company-1" in SE Asia bought ~$2.5B of servers in 2024–25; ≥$510M diverted to China; dummy servers staged for audits. Company-1 reportedly OBON (not charged) | **Liaw:** not guilty; trial **29 Mar 2027**; resigned from Supermicro. **Sun:** pleaded guilty **8 Oct 2026** (incl. obstruction); sentencing 8 Sep 2027. **Chang:** fugitive. Supermicro is not a defendant (grand jury subpoena June 2026) | [DOJ](https://www.justice.gov/opa/pr/three-charged-conspiring-unlawfully-divert-cutting-edge-us-artificial-intelligence); [CST CS-004](https://chipsmugglingtracker.org/cases/CS-004); [Financial News](https://www.financial-news.co.uk/super-micro-contractor-pleads-guilty-in-nvidia-chip-smuggling-case) |
| **Earthmade** | C.D. Cal., 2:26-cr-00618-ODW | Greg "Yiu Kong" Lui | >$300M of servers; >$176M from two Malaysian shipping firms (Jan–Oct 2024); A100/H100/RTX 4090 via MY/SG to China | Not guilty 5 Oct 2026; $1.5M bond; trial **5 Oct 2027**; five unindicted co-conspirators | [DOJ](https://www.justice.gov/opa/pr/california-man-arrested-smuggling-more-300-million-export-controlled-computer-servers-china); [CST CS-006](https://chipsmugglingtracker.org/cases/CS-006) |
| **Megaspeed (no charges)** | DOJ-led criminal probe | none charged | Investigation opened 2024; "no sell" list June 2025; Entity List 23 Nov 2026 | **No charges.** Megaspeed denies wrongdoing and has hired US counsel | [DOJ](https://www.justice.gov/opa/pr/joint-statement-department-commerce-and-department-justice-megaspeed-investigation); [Business Times](https://www.businesstimes.com.sg/singapore/megaspeed-has-hired-us-law-firm-review-export-control-compliance-says-singaporean-director) |

Three related cases could each get a small card. In **Zheng/Kelly/English**, Kelly and Zheng have pleaded guilty and are to be sentenced on 8 Dec 2026, and English pleaded not guilty ([CST CS-005](https://chipsmugglingtracker.org/cases/CS-005)). In **Geng/Yang (ALX Solutions)**, both have pleaded guilty and Yang got 12 months and a day ([CST CS-001](https://chipsmugglingtracker.org/cases/CS-001)). The **Singapore Aperia** case (fraud, not export control; next hearing 4 Jan 2027) can sit in a non-US panel alongside the **Taiwan Keelung B300** indictment, in which 74 of 130 Supermicro B300 servers reached China ([CST CS-007](https://chipsmugglingtracker.org/cases/CS-007)).

---

## 6. Chart-ready datasets

Each dataset below is ready to load. The caveats are part of each chart, not footnotes to skip. Two series are easy to mislabel. Nvidia's Singapore billing figure is an invoicing artefact; Nvidia says shipments to Singapore were under 2%. The Speedmatrix records show goods arriving in Malaysia, not leaving for China.

### 6a. Epoch AI: Malaysia-origin servers (HS 847150) recorded as China imports

**Units:** USD current; pieces; USD/unit. **Source:** China GACC via [Epoch AI data insight, 17 Sep 2026](https://epoch.ai/data-insights/malaysia-china-chip-smuggling) (CC BY; credit Isabel Juniewicz and Lucio Melito). **Caveats:** declared values are taken at face value; CIF/FOB difference not adjusted; chip contents unknown; China's origin attribution could be wrong. Epoch calls the pattern "consistent with" smuggling, not proof.

| Quarter | Value (USD) | Units | Avg $/unit |
|---|---|---|---|
| 2022 Q1 | 95,513,217 | 156,037 | 612 |
| 2022 Q2 | 124,777,743 | 188,508 | 662 |
| 2022 Q3 | 110,740,486 | 243,156 | 455 |
| 2022 Q4 | 102,067,889 | 154,114 | 662 |
| 2023 Q1 | 137,146,993 | 157,752 | 869 |
| 2023 Q2 | 129,890,576 | 222,636 | 583 |
| 2023 Q3 | 99,196,303 | 163,593 | 606 |
| 2023 Q4 | 103,707,716 | 162,652 | 638 |
| 2024 Q1 | 238,253,211 | 57,659 | 4,132 |
| **2024 Q2** | 384,533,741 | 4,549 | 84,531 |
| **2024 Q3** | 386,240,506 | 4,940 | 78,186 |
| **2024 Q4** | 925,765,754 | 7,826 | 118,294 |
| **2025 Q1** | 945,807,775 | 6,197 | 152,623 |
| **2025 Q2** | 1,107,754,767 | 11,978 | 92,482 |
| 2025 Q3 | 266,362,106 | 4,519 | 58,943 |
| 2025 Q4 | 91,154,889 | 6,977 | 13,065 |
| 2026 Q1 | 126,616,063 | 15,866 | 7,980 |
| 2026 Q2 | 268,776,900 | 19,027 | 14,126 |

The bold quarters add up to $3,750.1M and 35,490 units, matching Epoch's headline. Suggested chart: value as bars, unit price as a log-scale line, the window shaded, with vertical markers at Oct 2023 (BIS A800/H800 controls) and 14 Jul 2025 (MITI permit). Over the same period, quarterly unit counts fall from ~160k to ~5k while value rises fourfold. That is the visual signature of a shift in product mix toward AI servers.

| Period (Epoch) | Avg monthly value | Avg $/machine |
|---|---|---|
| Before (Jan 2022–Mar 2024) | $42M | $760 |
| Window (Apr 2024–Jun 2025) | $250M | $105,700 |
| Transition (Jul–Aug 2025) | $126M | $77,000 |
| After (Sep 2025–Jun 2026) | $50M | $11,600 |

| Mirror comparison, Apr 2024–Jun 2025 | Value | Units | $/unit |
|---|---|---|---|
| Malaysia's declared exports to China (DOSM value; Comtrade units) | ~$0.6B | 36,700 | ~$17,000 |
| China's recorded imports from Malaysia (GACC) | ~$3.75B | 35,500 | ~$106,000 |

| Importer of Malaysian-origin servers, Apr 2024–Jun 2025 | Avg $/unit |
|---|---|
| US | 1,500 |
| Singapore | 6,200 |
| Hong Kong | 11,700 |
| Japan | 23,000 |
| China | 106,000 |

Epoch converts the window to ~150k H100-equivalents (range: as low as ~50k if the servers were mostly H20s, ~180k if weighted by the shipment mix). That is roughly a quarter of its 660k median for total smuggling through 2025 ([Epoch AI](https://epoch.ai/data-insights/malaysia-china-chip-smuggling); [Epoch report](https://epoch.ai/publications/chip-smuggling)). The quarterly Malaysian series is not on the page; build it from the [Colab notebook](https://colab.research.google.com/drive/1nPrVnj8flJvpB05573lQM2OIDsZ1JynZ?usp=sharing).

### 6b. Nvidia: Singapore billing vs shipments

**Units:** USD millions. **Source:** Nvidia SEC filings. **Caveat:** billing location ≠ shipping location. Nvidia says "Shipments to Singapore were less than 2% of fiscal year 2025 total revenue," and that over 99% of controlled data-centre compute billed to Singapore in H1 FY26 was for US-based customers ([FY2025 10-K](https://www.sec.gov/Archives/edgar/data/1045810/000104581025000023/nvda-20250126.htm); [10-Q Jul 2025](https://www.sec.gov/Archives/edgar/data/1045810/000104581025000209/nvda-20250727.htm)).

| Billing location (USD M) | FY2023 | FY2024 | FY2025 |
|---|---|---|---|
| United States | 8,292 | 26,966 | 61,257 |
| **Singapore** | 2,288 | 6,831 | **23,684 (18%)** |
| Taiwan | 6,986 | 13,405 | 20,573 |
| China (incl. HK) | 5,785 | 10,306 | 17,108 |
| Other | 3,623 | 3,414 | 7,875 |
| Total | 26,974 | 60,922 | 130,497 |
| *Singapore shipments (Nvidia's disclosure)* | — | — | *<2% of total (<~$2.6B)* |

| Singapore billing, quarterly (USD M) | Value | Source |
|---|---|---|
| Q1 FY2024 (Apr 2023) | 762 | [10-Q](https://www.sec.gov/Archives/edgar/data/1045810/000104581023000093/nvda-20230430.htm) |
| Q3 FY2024 (Oct 2023) | 2,702 | [10-Q](https://www.sec.gov/Archives/edgar/data/1045810/000104581023000227/nvda-20231029.htm) |
| Q1 FY2025 (Apr 2024) | 4,037 | [10-Q](https://www.sec.gov/Archives/edgar/data/1045810/000104581024000124/nvda-20240428.htm) |
| Q2 FY2025 (Jul 2024) | 5,622 | [10-Q](https://www.sec.gov/Archives/edgar/data/1045810/000104581025000209/nvda-20250727.htm) |
| Q3 FY2025 (Oct 2024) | 7,697 | [10-Q](https://www.sec.gov/Archives/edgar/data/1045810/000104581024000316/nvda-20241027.htm) |
| Q2 FY2026 (Jul 2025) | 10,156 (22%) | [10-Q](https://www.sec.gov/Archives/edgar/data/1045810/000104581025000209/nvda-20250727.htm) |

From Q3 FY2026, Nvidia reports revenue by customer headquarters and has recast prior periods. Singapore no longer appears as a line. On the new basis, FY2025 China (incl. HK) rises to $25,048M and FY2026 China is $19,677M ([FY2026 10-K](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/nvda-20260125.htm)). The chart should note this break in the series rather than suggest Nvidia stopped disclosing geography.

### 6c. BIS enforcement capacity

**Units:** funded positions; officers. **Sources:** [GAO-25-107431](https://www.gao.gov/assets/gao-25-107431.pdf); [BIS FY2026 budget submission](https://www.commerce.gov/sites/default/files/2025-06/BIS-FY2026-Congressional-Budget-Submission.pdf). **Caveat:** GAO counts funded positions, not special agents, and its data stops at FY2024. Keep people and dollars on separate panels.

| Metric | FY2013 | FY2024 | FY2026 request |
|---|---|---|---|
| BIS total funded positions | 403 | 585 (52 vacant) | +226 positions requested for EE/ECOs |
| Export Enforcement positions | 171 | 247 (+44%) | +193 special agents |
| Overseas Export Control Officers | — | 12 (10 cities) | +18 (to 30) |
| Avg cases per EE field agent | — | ~23 (vs 6–10 at FBI/HSI) | target 6–10 |
| EE line, enacted | — | $54.708M (FY2024) | — |

Figures for the FY2026 enacted budget ($235M) and the FY2027 request ($450M) appear only in secondary sources ([TIMEWELL](https://timewell.jp/en/columns/bis-budget-fy2026-export-control-enforcement); [ALS](https://www.als-int.com/insights/posts/bis-export-enforcement-surge-penalties-2026)). Leave them out of the chart until they are confirmed from primary documents.

### 6d. Speedmatrix inbound shipment records (Sayari)

**Units:** shipment-record counts, not values or quantities. **Source:** Sayari, receiver name ~ "Speedmatrix", 2025-01-02 to 2026-02-26, 2,063 records (2,033 to the Speedmatrix Sdn Bhd entity). **Caveats:** a monthly series could not be produced because the facet date filters were ignored; one name variant is fuzzy-matched; records show arrival in Malaysia only.

| Supplier | Sayari ID | Records |
|---|---|---|
| Aivres Systems Inc | AyIzhROGRdxVhVGRWL0WnQ | 1,294 |
| Giga Computing Technology | uS70FSscYjnSmIHjz_I0rA | 181 |
| Aivres System Inc (variant) | p9aA1h4SjcNJk2MekYFu_g | 128 |
| Xiamen Yuanchou Intelligent | 6iQfmoYweZee137YJkw4UQ | 110 |
| H3C Technologies | 9KViECJu7rCSg7ZNIYDtmg | 80 |
| Megaspeed International Pte Ltd | FN6-5HO_izVKgXRmQfy1jg | 50 |
| Wuhan Huagong International | wp3Fe2ywg-ptuj6zpcdIUA | 45 |
| Accelink Technologies | — | 21 |
| Luxshare Technologies | l_HXHlRY2VnhcCaR-f0-2A | 15 |
| Zhejiang Zhaolong Interconnect | — | 15 |
| VFO International Group | — | 10 |
| Eoptolink / Source Photonics | — | 7 each |

| HS code | Description | Records |
|---|---|---|
| 851762 | Switching/routing/transceivers | 512 |
| 847330 | Parts of 8471 machines | 459 |
| 847150 | Servers/processing units | 354 |
| 854442 | Cables with connectors | 263 |
| 847180 | Other ADP units | 65 |

| Departure country | Records |
|---|---|
| USA | 802 |
| China | 638 |
| Hong Kong | 350 |
| Taiwan | 121 |
| Malaysia | 66 |

In the Aivres→Malaysia buyer ranking, Speedmatrix leads with 1,424 records. Next are Innospec (1,143), Titanicom Tech (80), Bitdeer Malaysia (51) and Aolani Cloud (8). A "Megaspeed" receiver-name query is unusable without filtering by entity ID: 2,641 matches, mostly unrelated East and Central African "Mega Speed" firms.

---

## 7. New findings cards: six patterns the records support

Each card pairs a registry or trade fact with the strongest caveat against reading it as wrongdoing.

**Card 1. BIS listed a Malaysian subsidiary under an Indonesian-style name.** The rule's "Pt Megaspeed International" sits under Malaysia at the same Johor and Klang addresses as Megaspeed International Sdn Bhd and Speedmatrix. Sayari carries "Pt Megaspeed International" as an alias of the Malaysian company. The real Indonesian PT, 99% Megaspeed-owned and trading with Giga Computing, is not listed. *Tags:* [list] [registry]. *Caveat:* the identification is our inference; BIS has published no per-entity reasoning ([govinfo](https://www.govinfo.gov/content/pkg/FR-2026-11-25/html/2026-23999.htm); [Sayari](https://graph.sayari.com/resource/entity/URvHx-DKHorck1VqtP1WTg)).

**Card 2. An Alibaba unit holds a charge over the listed subsidiary's assets.** On 18 Jun 2024, four months after Speedmatrix was incorporated, it granted Apex a security interest over specified IT and network equipment and IP. The charge was still undischarged in November 2026. Reuters reports Apex prepaid about US$4.2bn to Megaspeed and others for compute capacity, and Speedmatrix reported ~RM8.8bn of assets at the end of its first financial period. *Tags:* [registry] (SSM, via press) [reported] [list]. *Caveat:* Reuters' source says such prepayments are common. Alibaba calls the listing "erroneous" and says Apex never diverted chips. The Alibaba-financing claim was first pushed by Culper Research, which is short Nvidia ([Business Times](https://www.businesstimes.com.sg/companies-markets/telcos-media-tech/alibaba-megaspeed-financing-link-traced-singapore-malaysia-units-amid-nvidia-chip-scrutiny); [Independent/Reuters](https://www.the-independent.com/asia/china/profile-megaspeed-ai-nvidia-scandal-b3091114.html)).

**Card 3. Three OEMs' hardware turned up at one Huang-linked Shanghai site.** Lender filings put 22 Dell H800 servers (bought by Aperia), 52 Supermicro and 119 Gigabyte servers, and later a Gigabyte GB300 NVL72 rack and a GB200 server, at the Yangtze River Delta Project. Registry data ties the pledging companies to Huang Le's family: Huang Yu was Shuoyao's chairman, and Huang Le appears historically as the Longteng group's 99% chairman. *Tags:* [reported] [registry]. *Caveat:* Bloomberg says Huang Le's personal involvement is not established and it has no evidence that Megaspeed diverted hardware there. Supermicro denies any link. Gigabyte says its rack was a licensed sample sent to Malaysia ([Post Guam/Bloomberg](https://www.postguam.com/news/world/nvidia-blackwell-tech-used-at-china-site-tied-to-alice-huang/article_4c98edf3-1830-4240-b8ce-1548ad7da6c6.html); [TrendForce](https://www.trendforce.com/news/2026/11/30/news-gigabyte-says-shanghai-gb300-rack-was-malaysian-customer-sample-denies-introducing-alice-huang-to-jensen)).

**Card 4. Ownership changed hands in under 30 days, and the new address was an interior-design firm.** C4ADS found all 10M Megaspeed shares moved from Huang Le to a Swiftdata company that was weeks old, for US$10M. Tan Yong Pong was installed as director the same day, and C4ADS assesses that Huang "may have retained practical control" as of late 2025. Swiftdata's 2026 registered address was occupied by an unrelated firm, and a family member said Tan was believed to be in China. *Tags:* [registry] [reported]. *Caveat:* Megaspeed says Huang left on 30 Aug 2025 and that the reporting is "not supported by verifiable evidence." Tan says the company has cooperated with BIS inspections ([C4ADS](https://c4ads.org/wp-content/uploads/2026/09/Covert-Compute-C4ADS.pdf); [Business Times/ST](https://www.businesstimes.com.sg/companies-markets/swiftdata-owner-nvidia-linked-megaspeed-lists-address-occupied-interior-design-firm); [Kathmandu Post](https://kathmandupost.com/world/2026/11/16/megaspeed-says-alice-huang-left-the-company-in-august-2025)).

**Card 5. China recorded six times what Malaysia declared, and the gap closed when Malaysia required permits.** Over April 2024–June 2025, China logged $3.75B of Malaysian-origin servers at ~$106k each. Malaysia declared ~$0.6B at ~$17k, for nearly the same number of machines. The flow collapsed within about two months of MITI's July 2025 permit rule. *Tags:* [trade] (national statistics). *Caveat:* Epoch tested and rejected routing, reclassification and demand explanations, but says the data is consistent with smuggling, not proof of it. The data names no companies, so the site must not link it to Megaspeed ([Epoch AI](https://epoch.ai/data-insights/malaysia-china-chip-smuggling)).

**Card 6. A one-third Inspur affiliate is the listed group's biggest supplier.** Aivres, formerly Inspur Systems, accounts for about 1,422 of Speedmatrix's ~2,033 inbound records, including NVL72 NVLink switch trays in December 2025. The NYT counted ≥$5.6B of Aivres exports to Southeast Asia. Inspur's reported ~33% stake sits below the 50% line in the Affiliates rule, which is itself suspended until 10 Jan 2027. *Tags:* [trade] [reported] [list]. *Caveat:* Aivres is an Nvidia "elite" partner, is not listed, and has not been accused of wrongdoing. The shipments are legal exports into Malaysia ([CBS/NYT](https://www.cbsnews.com/news/nvidia-china-ai-chips-computing-sales/); [Asia Times](https://asiatimes.com/2026/09/nvidia-chip-export-loophole-clouds-us-china-ai-summit-talks/); Sayari).

For the proxy scorecard, add two indicators. Speedmatrix's suppliers are concentrated: one OEM family supplies about 70% of its records. And several listed entities share officers and addresses: El Regina bte Tajudin and Ang Kong Siang across the Malaysian companies, and identical addresses for Speedmatrix and "Pt Megaspeed International."

---

## 8. Open questions and unverified claims

Several claims the site may be tempted to use are not yet verified. Treat them as open.

| # | Open question | Status / what would resolve it |
|---|---|---|
| Q1 | Is the rule's "Pt Megaspeed International" definitely Megaspeed International Sdn Bhd? | Strong inference from addresses and Sayari alias; ask BIS or check for a correction notice |
| Q2 | Who owns WFCT Cayman Holdings, and why did MSFusion leave the Megaspeed group? Speedmatrix's lawsuit against MSFusion is reported but undocketed | Cayman registry; Malaysian court records |
| Q3 | Megaspeed (Thailand): DBD number, incorporation date and directors; whether director Naphatson Khwanthong (MSFusion) links to it | Thai DBD lookup |
| Q4 | Megaspeed SG's 13 director relationships and its US subsidiary are not enumerated | Full ACRA pull |
| Q5 | Does Huang Le control NeXPower Japan (Caixin, single source)? | Japanese corporate register |
| Q6 | Gigabyte's "Malaysian customer" for the GB300 sample is unnamed. Any Speedmatrix link is speculation | Gigabyte disclosure; MITI permit records |
| Q7 | Shanghai Longjie Yaoteng's registry identity; the Chinese name 科栈 for Kezhan has no press confirmation | Qichacha/Qizhidao |
| Q8 | Bloomberg's ~$787M of GB300 imports by Megaspeed after the "no sell" listing, and C4ADS's US$4.6B import total (date range differs between its PDF and web page) | Bloomberg original; C4ADS clarification |
| Q9 | NYT claim that Nvidia GC Tim Teter contacted Commerce in Aug 2025 and that this halted work (seen only via an X post) | NYT original |
| Q10 | SEC civil probe (WSJ) and California AG subpoena: neither confirmed | SEC/AG statements; 10-Q due ~4 Dec |
| Q11 | NVDA prices 13–20 Nov conflict ($166.19 close on 12 Nov vs a $125.53 prior close on 23 Nov) | Market data |
| Q12 | Is CBS's "Li" at AGCC the same person as Yuxing chairman Li Qiang? Who is CEO of which RiCloud entity (Yan He vs Cong Yu)? | AGCC filings; California SOS |
| Q13 | MSS-recruitment allegation against Huang Le: anonymous US-intelligence sourcing only; DOJ "has not reached a conclusion"; China denies | Any charging document |
| Q14 | Whether any Aperia-sold server reached a Megaspeed entity; no Sayari path between Aperia and Megaspeed was checked | Sayari shortest-path; Singapore court filings |
| Q15 | Malaysian Home Ministry and PM statements reached us through an aggregator only | Bernama/The Star originals |
| Q16 | Monthly Speedmatrix shipment series, and Giga↔Megaspeed pair counts | Page through Sayari shipment exports by entity ID |
| Q17 | Primary texts of FR 2026-00789 and 2026-22793, the 15% revenue-share arrangement, and the FY2026 enacted BIS budget | federalregister.gov; P.L. 119-74 |

---

## Conclusion

The new records change the site's core argument. The most solid layer of the story is not the espionage allegation or the Shanghai hardware. It is the ordinary corporate plumbing: a weeks-old holding company taking all of Megaspeed's shares within a month, an Alibaba unit holding a charge over a listed subsidiary's equipment, shared nominee secretaries and addresses across three Malaysian companies, and a single Inspur-descended supplier filling most of the inbound manifests. All of it comes from registries and customs data, and all of it can be drawn on the map with "registry" or "trade" edges. The diversion itself, meaning hardware leaving Megaspeed's control and reaching China, is still visible only through lender filings and press reporting, and Bloomberg itself declines to tie it to Megaspeed. The site should show that gap honestly, with solid lines up to Malaysia and dashed "reported" lines beyond it.

The policy record points the same way. Enforcement has worked through the routing layer: Malaysia's July 2025 permit (after which Epoch's corridor collapsed), the 19 Nov five-country licence rule, and an Entity List action aimed at Southeast Asian hosting companies. It has not worked through the ownership layer. The Affiliates rule remains suspended, and Aivres sits below its threshold anyway. Former NSC official Chris McGuire argues that leaving out the foreign direct product rule means the Megaspeed listing barely touches Taiwan-made Nvidia hardware ([2paragraphs](https://2paragraphs.com/2026/11/ex-nsc-director-says-commerce-adding-megaspeed-to-entity-list-has-zero-effect)). The dates to watch are 23 Dec (end of the in-transit window), 10 Jan 2027 (Affiliates-rule suspension expires) and any charging decision in the DOJ Megaspeed probe. Each would decide whether the site's "list" edges come to carry legal weight or stay mostly symbolic.
