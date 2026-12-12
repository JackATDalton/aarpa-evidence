# 26 — Non-academic brain drain: Australian inventors (patent data), 2001–10 and updated to 2020

The question: does Australia lose technologists (not only academics), and has it got worse? This file checks a summary pasted from another chat against primary sources, then updates the figures with USPTO PatentsView data.

## Bottom line
**Australia's inventor emigration rate has risen steadily for four decades, and the US takes about 60% of those who leave.**

**Rate:**
- 6.7% (1981–90), 9.6% (1991–2000), 10.6% (2001–10), **13.4% (2011–20)**, 14.9% (2016–20) of Australian-origin inventors were patenting abroad.
- That is roughly a doubling since the 1980s, but a gradual rise, not a jump in the 2000s.

**Net balance:** in my update there is **no clear net loss.**
- Gross inflows and outflows of inventors are roughly equal in every period.
- The 2001–10 net loss in the WIPO data (Miguelez & Fink 2013) depends on counting by *nationality*. My method can't reproduce that (see caveats).

**Strength:**
- WIPO 2001–10 figures: **moderate** (official WIPO working paper, verified against the tables, but counts are inventor-patent records, not people).
- My 1981–2020 update: **weak–moderate** (own, unpublished analysis on official USPTO data, with a proxy for nationality).
- Older Senate/Hugo skilled-emigration figures: **moderate but dated** (2005).

**Status of the pasted summary:** mostly accurate, with three material corrections (section A, below).

---

## Key evidence

### A. WIPO inventor-migration database (verified against the PDF)
**Miguelez E, Fink C (2013), "Measuring the international mobility of inventors: A new database", WIPO Economics & Statistics Series, Working Paper No. 8.**
https://www.wipo.int/edocs/pubdocs/en/wipo_pub_econstat_wp_8.pdf

The database uses international patent applications (PCT), which record each inventor's nationality and residence, for 1978–2012.

| Figure | Value | Where |
|---|---|---|
| Australian inventors resident abroad, 2001–10 | 5,631 | Table 4 (PDF p.19) |
| Foreign inventors resident in Australia, 2001–10 | 4,427 (of 39,515 AU residents) | Table 4 |
| Net, 2001–10 | **−1,204** | derived |
| Same, 1991–2000 | 1,224 abroad vs **2,051** immigrants, i.e. **net +827** | Table 3 (p.18) |
| Emigration rate = diaspora/(residents + diaspora) | 2001–10: 5,631/(39,515+5,631) = **12.5%**; 1991–2000: 1,224/(18,842+1,224) = **6.1%** | formula p.12; derived from Tables 3–4 |
| Australia → US corridor | 3,241 (2001–10); 569 (1991–2000) | Tables 6, 5 |
| UK → Australia corridor | 576 (1991–2000) | Table 5 |
| AU inventor *immigration* rate | 10.89% (1991–2000), 11.20% (2001–10) | Table 2 |

**Corrections to the pasted summary:**
1. **The counts are not people.** They are "unique combinations of patent numbers and names" (p.10), with no name disambiguation (pp.10–11). "5,631 Australian inventors abroad" should read "5,631 inventor-patent records". Prolific inventors are counted once per patent.
2. **Australia was a net *importer* of inventors in 1991–2000** (2,051 in vs 1,224 out). The summary presented only the 2001–10 net loss.
3. **Part of the 1990s-to-2000s rise may be a recording change.** From 2004, every PCT application automatically designated the US, which raised nationality coverage (pp.9–11). Australia's coverage was already high overall (95.6%, Table 1), so the effect is probably modest, but treat "doubling" with care.

Also: the database **cannot be extended past September 2012**. The US America Invents Act ended the requirement that inventors be listed as applicants, so PCT records largely stopped recording inventor nationality (pp.9, 11).

### B. Update: PatentsView, my own analysis (reproducible in `26-data/`; public repo: https://github.com/JackATDalton/au-inventor-mobility)
**Data:**
- USPTO PatentsView bulk tables, release of April 2025: `g_inventor_disambiguated`, `g_location_disambiguated` and `g_application`.
- The PatentsView site has moved to the USPTO Open Data Portal, which requires a personal API key, so I retrieved the identical public files from the **Internet Archive** (capture of 6 May 2025).
- Coverage: US-*granted* patents, dated by US filing date. The latest filing date in the sample is 8 Nov 2024.

**Method:**
- **Unit:** the *disambiguated inventor* (a person, not a patent record).
- **Australian-origin:** the inventor's earliest patent lists an Australian address. This is a proxy for nationality.
- **Rates:** same formula as WIPO, computed over windows. An inventor's location in a window is the address on their last patent in that window.
- **Sample:** 39,482 inventors ever listing an Australian address (259,513 inventor-patent rows), of whom 31,726 are Australian-origin. 982 rows (0.4%) lacked a date or country and were dropped.

**Window results** (`out/windows.csv`):

| Window | AU-resident inventors | Immigrants (first patent abroad) | AU-origin abroad | Emigration rate | Share of diaspora in US |
|---|---|---|---|---|---|
| 1981–90 | 4,195 | 305 | 303 | **6.7%** | 54% |
| 1991–2000 | 7,693 | 856 | 820 | **9.6%** | 64% |
| 2001–10 | 12,032 | 1,734 | 1,423 | **10.6%** | 61% |
| 2011–20 | 16,123 | 2,809 | 2,501 | **13.4%** | 59% |
| 2016–20 | 10,780 | 2,046 | 1,881 | **14.9%** | 60% |
| 2021–24 | 3,899 | 830 | 966 | (19.9%, *unreliable*) | 63% |

**Calibration:** my 2001–10 rate (10.6%, people) is close to WIPO's 12.5% (records, by nationality). That gives some confidence the proxy is sensible.

**Gross moves** (an inventor's consecutive patents switch country; `out/moves_by_year.csv`):

| Period | AU → abroad | of which to US | Abroad → AU | of which Australian-origin returning | Net |
|---|---|---|---|---|---|
| 1991–95 | 545 | 351 | 524 | 51 | −21 |
| 1996–2000 | 888 | 559 | 934 | 92 | +46 |
| 2001–05 | 1,266 | 781 | 1,411 | 176 | +145 |
| 2006–10 | 1,482 | 880 | 1,648 | 215 | +166 |
| 2011–15 | 2,257 | 1,316 | 2,339 | 284 | +82 |
| 2016–20 | 2,800 | 1,639 | 2,926 | 371 | +126 |

**Destinations, 2011–20** (`out/out_destinations.csv`): US 2,955; UK 612; **China 397** (up from 65 in 2001–10); Canada 176; Germany 136.

**Leavers vs stayers** (`out/productivity.csv`):
- Australian-origin inventors who ever patent abroad have far more patents (median 4–5 vs 1; 41–57% have 5 or more, vs 9–17% of stayers).
- **Don't use this as a performance result.** Detecting a move requires at least two patents, so leavers have more patents by construction.
- Before their first foreign patent, leavers had about 2.0–2.8 patents, no more than stayers' lifetime average (2.3–3.8). So there is no sign that the most prolific Australian inventors are disproportionately the ones who leave.

### C. Skilled emigration generally (dated)
**Senate Legal and Constitutional References Committee (2005), *They still call Australia home: Inquiry into Australian expatriates*, ch. 2**, drawing on Hugo, Rudd & Harris (2003) for CEDA. Read via Internet Archive copy of https://www.aph.gov.au/.../expats03/report/c02.
- **Para 2.34:** over the five years to 2002-03, Australia lost skilled residents equal to "about five per cent of the stock of employed professionals" (a gross loss). Yet "the overall balance of movement of skilled persons ... remains in Australia's favour".
- **Para 2.34:** a net loss in "other natural and physical science professionals" of around 11%.
- **Para 2.34:** Hugo told the committee "Quantitatively, we do have a net gain from migration; there is no question of it". The report also quotes his finding that "overall, Australia undoubtedly experiences a brain gain".
- **Para 2.5:** "over two-thirds" of long-term resident departures in 2002 were "professionals, para-professionals, managers or administrative occupations". The pasted summary narrowed this to "professionals or managers".
- **Para 2.6:** 51.6% of long-term resident departures were aged 20–34.
- **Para 2.8:** the overall return rate of residents leaving long-term or permanently is about 75%. Use this rather than Advance's "two-thirds return", which I did not verify; Advance is an advocacy group.

### D. Do migrant inventors perform better? (international)
**Bernstein S, Diamond R, Jiranaphawiboon A, McQuade T, Pousada B (2022, rev. Aug 2025), "The Contribution of High-Skilled Immigrants to Innovation in the United States", NBER WP 30797**, https://www.nber.org/papers/w30797
- Abstract: immigrants are 16% of US inventors but "authored 23 percent of patents". A model implies immigrants account for 32% of aggregate US innovation, more than half via spillovers to US-born collaborators.
- Earlier versions said "23 percent of total innovation output". Cite the revised wording.
- Not Australia-specific.

### E. Startups and founders: colour only
- Atlassian's 2022 redomicile to the US and reporting on AI founders moving to San Francisco (*Capital Brief*, *Forbes Australia* 2023) are **journalism and case studies**. There is no comparative dataset.
- The pasted summary's Conry Tech example (Canadian funding after failing to raise in Australia) is from *Forbes Australia*. I have not verified it, so treat it as anecdote.

---

## Counter-evidence and caveats
- **No clear net loss in the updated data.** Gross inflows roughly equal outflows in every five-year period since the 1990s. A "losing more than we gain" claim rests only on WIPO's 2001–10 nationality figures, which can't be updated.
- **My nationality proxy cuts both ways:**
  - It **misses Australians who left before their first patent**, e.g. those who did a US PhD and patent only in the US. That understates the diaspora, probably substantially.
  - It **counts Australians who first patented abroad and then came home as "immigrants"**. That overstates immigration.
  - So the *net* figures here aren't a nationality balance. The **emigration-rate trend** is the more robust result.
- **US-granted patents only:** inventors who patent only in Australia or Europe are excluded. The US-centric data may inflate US destinations.
- **2021–24 is unreliable:** many patents filed then were still pending at the April 2025 data cut, so AU residents fall from 10,780 to 3,899. Don't quote the 19.9%.
- **Patenting ≠ innovation:** this covers only inventors who patent, and is skewed to firms that file in the US.
- **The growing China destination** (397 moves, 2011–20) may partly reflect multinationals relocating staff (e.g. R&D centres) rather than individual career choices.

## Suggested use
- **"Consequences" (brain drain):**
  - The strongest *defensible* line: *the share of Australian-origin inventors patenting abroad has roughly doubled since the 1980s, to about 13–15% in 2011–20, and the US takes about 60% of them.* Cite it as your own analysis of USPTO PatentsView data, with the WIPO 2001–10 figures as published corroboration.
  - **Avoid "we lose more than we gain"** unless you limit it to WIPO's 2001–10 nationality data and add the record-count caveat.
- **Link to AARPA:** the emigration evidence is about *technologists*, the people an ARPA hires and funds. This fits better than academic-citation data. It supports a "missing career paths for applied technologists" argument (cf. files 18–19), not a numbers crisis.
- **Pair with file 05:** academic scientists show a net *inflow* (GlobSci) and an OECD-average emigration rate (18.3%). Inventors show a rising emigration rate. That contrast is itself a point worth making.

## Gaps
- A nationality-based update after 2012 is not possible from PCT data. Possible alternatives:
  - OECD REGPAT plus name-ethnicity methods;
  - LinkedIn-based talent-flow data (e.g. OECD/LinkedIn), which is not open.
- Citation-weighted performance of leavers vs stayers. It would need the PatentsView citation table (about 2 GB) and a pre-move design. Doable if wanted.
- **Denholm review (SERD) submissions mentioning ARPA/DARPA:** not done. The consultation site's API signs each request with a token-based anti-automation check, and I won't script around it. Options:
  - Jack downloads or exports the submissions, and I scan them locally;
  - request a bulk copy from the review secretariat.
