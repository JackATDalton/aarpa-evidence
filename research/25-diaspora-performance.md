# 25 — Do Australian-trained researchers abroad outperform those at home?

The question: compare novelty, prize-winning and citations for researchers with an Australian undergraduate degree who work abroad versus in Australia, over about 50 years.

## Bottom line
**No published study answers this for Australia.** I assembled three pieces of evidence:
1. **Prizes:** a tally of elite-prize winners with an Australian first degree since 1976.
2. **Citations:** my own ORCID → OpenAlex analysis.
3. **International studies** of migrant vs stayer scientists.

All three point the same way. **Australian-trained researchers working abroad have markedly higher citation impact** (about 2.3× total citations and 1.4× h-index, after controlling for graduation cohort and field). They also **win a disproportionate share of top prizes**: half of Nobel/Fields winners with an Australian first degree since 1976 did the work abroad, while only about 18% of Australian-origin scientists live abroad.

**But none of this separates selection (the best leave) from treatment (leaving makes people better).** The international literature suggests both operate.

**Strength:**
- prizes: **weak** (n = 6 for Nobel/Fields);
- citations: **weak–moderate** (my own, unpublished, non-causal analysis on a convenience sample);
- international mover's advantage: **moderate** (peer-reviewed, partly addresses selection).

**Novelty:** not measured. See Gaps.

**Important framing:** this is my own original analysis, not a published source. If you use it, present it as indicative or as your own back-of-envelope analysis, with the method stated, or leave it out. Reviewers asked for published evidence.

---

## Key evidence

### A. Prizes (1976–2026)
**Method:**
- Candidates come from Wikidata (people with an education entry at an Australian institution plus a major prize; queries in `25-data/q1.rq`, `q2.rq`).
- I kept people whose **first or undergraduate degree** was Australian.
- I classified each by **where the prize-winning work was done**, from my knowledge plus the prize citations.
- **Verify each against the official prize citation before quoting.**

**Tier 1: Nobel (science) and Fields Medal**

| Winner | Prize | AU first degree | Work done |
|---|---|---|---|
| Peter Doherty | Nobel Medicine 1996 | BVSc, Univ. of Queensland | **Australia** (ANU John Curtin School, 1973–75) |
| Barry Marshall | Nobel Medicine 2005 | MBBS, UWA | **Australia** (Perth) |
| Robin Warren | Nobel Medicine 2005 | MBBS, Adelaide | **Australia** (Perth) |
| Elizabeth Blackburn | Nobel Medicine 2009 | BSc, Melbourne | **Abroad** (Yale/Berkeley/UCSF) |
| Terence Tao | Fields 2006 | BSc, Flinders | **Abroad** (UCLA) |
| Akshay Venkatesh | Fields 2018 | BSc, UWA | **Abroad** (Stanford/Princeton) |

- **Result: 3 in Australia, 3 abroad.** All three Australia-based wins are in medicine. Both Fields Medals were won abroad.
- **Excluded:**
  - Brian Schmidt (Nobel Physics 2011): US undergraduate degree; the work was done in Australia.
  - Rolf Zinkernagel (Swiss degree).
  - John Harsanyi (Hungarian first degree; Sydney MA).
  - Raj Reddy (Turing 1994; UNSW master's only).
  - John Cornforth (Nobel 1975; Sydney BSc; work done abroad) falls just outside the 50-year window.

**Tier 2: other major prizes (more incomplete; verify)**
- **Abroad:**
  - Robert May (Crafoord 1996; Sydney BSc; Princeton/Oxford);
  - Marc Feldmann (Crafoord 2000, Lasker 2003; Melbourne MBBS; London);
  - John Gorman (Lasker 1980; Melbourne; Columbia);
  - Bruce Stillman (Gairdner 2019; Sydney BSc; Cold Spring Harbor);
  - Geordie Williamson (Breakthrough *New Horizons* 2017, an early-career prize rather than the main Breakthrough Prize; Sydney BSc; MPI Bonn 2011–16).
- **Australia:**
  - Donald Metcalf (Lasker 1993; WEHI);
  - Graeme Clark (Lasker 2013; Melbourne);
  - Jacques Miller (Lasker 2019, Japan Prize 2018; Sydney MBBS; WEHI, though his thymus discovery was in London);
  - Ken Freeman (Gruber 2014; UWA BSc; Mount Stromlo).
- **Unclassifiable:** Matthew Bailes (Shaw 2023): I couldn't find his undergraduate institution.

**Reading:**
- About 18% of Australian-origin scientists are abroad (GlobSci, file 05).
- Under random allocation, about 1 in 6 of these prizes would go to people abroad. The actual share is about 1 in 2 (tier 1) and about 5 of 9 classified in tier 2.
- That over-representation is consistent with selection, treatment, or both. It is also consistent with **field mix**: mathematics talent concentrates in the US, while medicine prizes are won at home (WEHI and Perth).

### B. Citations: ORCID → OpenAlex analysis (my own; reproducible in `25-data/`)

**Method:**
1. Sampled 4,772 ORCID records affiliated with a Go8 university (random offsets within the first 10,000 search results per university; `orcid_sample.py`).
2. Kept people with an **Australian bachelor's-level qualification**, a **PhD**, a **current employer** and **3 or more works** in OpenAlex.
3. Defined "abroad" as current employment in a high-income research country.
4. Matched to OpenAlex author metrics (total citations, h-index, 2-year mean citedness).
5. Ran OLS of log(1 + metric) on an abroad dummy, with 5-year bachelor-cohort and OpenAlex-field fixed effects, plus a 300-draw bootstrap.

**Sample:** n = **482** (69 abroad: US 21, UK 15, Germany 7, Singapore 7, Canada 6, others). Bachelor cohorts run from the 1960s to the 2020s, most from 1990 onwards.

| Metric | Abroad vs Australia (cohort and field adjusted) | 95% CI |
|---|---|---|
| Total citations | **× 2.28** | 1.61–3.23 |
| h-index | **× 1.40** | 1.20–1.61 |
| 2-year mean citedness | **× 1.37** | 1.11–1.71 |

- **Robustness:** excluding Asian destinations (Singapore, Hong Kong, Japan) gives citations ×2.37, h ×1.42.
- **Raw medians by bachelor cohort** (h-index, abroad vs Australia):

  | Cohort | Abroad | Australia |
  |---|---|---|
  | ≤1995 | 27 | 23 |
  | 1996–2005 | 29.5 | 16 |
  | 2006–15 | 12 | 7.5 |
  | 2016+ | 6.5 | 4 |

  - The gap is **largest for the 1996–2015 cohorts**.
  - Abroad cells are small (n = 12–24).

**Caveats (serious):**
- **Selection, not causation.** People who leave may be stronger to begin with. Nothing here measures pre-departure ability.
- **ORCID coverage.** Its records start around 2012 and are self-reported. Older researchers in the sample are those who later built ORCID profiles, so "50 years" is only nominally covered.
- **Sampling frame.**
  - Everyone sampled lists a Go8 affiliation. The abroad group is therefore people who *kept* an Australian affiliation on their profile, and probably under-represents emigrants who left early.
  - "Abroad" may include international students returning home. I excluded lower-income destinations to limit this; Australian-origin cannot be confirmed.
- **Measurement noise.** OpenAlex author disambiguation is imperfect, and citations measure visibility, not quality. Sugimoto has argued that citation scores are not a good measure of scientific quality.
- **Small n abroad (69).** The CIs above reflect this.
- **Unpublished.** Not peer-reviewed. If quoted, it is your analysis.

### C. International evidence (published)
- **Franzoni C, Scellato G, Stephan P (2014), "The mover's advantage: The superior performance of migrant scientists", *Economics Letters* 122(1):89–93** (NBER WP 18577).
  - Based on GlobSci data (16 countries, including Australia).
  - Migrant scientists outperform domestic ones. The result **persists when migration is instrumented** by childhood migration, to limit selection.
  - Among the mobile, returnees perform better than the foreign-born (except in the US), and generally no worse than compatriots who stay abroad (NBER version; abstract-level, **verify** against the paper's tables).
- **Sugimoto CR et al. (2017), "Scientists have most impact when they're free to move", *Nature* 550:29–31.** About 40% higher citation rates for mobile scholars (ORCID-based; mobility in general, not a home/abroad split).
- **Kahn S, MacGarvie M (2016), *Research Policy* 45(6):1304–1322.**
  - Compares 249 Fulbright scientists *required* to leave the US with 249 controls, a quasi-experiment on returning home.
  - The return requirement mainly benefits weak-science countries.
  - The 2013 working-paper version reports that return depresses output mainly for researchers from **poorer** countries. This suggests the "cost of being in Australia" should be modest for a rich country (**verify** in the final version).

---

## Counter-evidence and caveats
- **Selection is the elephant.** A hostile reader will say the best Australians go to Harvard, and of course they are cited more. Franzoni et al.'s instrumented result is the best answer, but it is not Australia-specific.
- **Australia's emigration rate is average** (18.3%, mid-table among 14 OECD countries; file 05 addendum). A performance gap therefore implies a *who-leaves* problem, not a *how-many-leave* problem.
- **Home-grown Nobels are all in medicine,** which reflects Australia's strong medical research institutes (WEHI etc.). It cuts against a blanket claim that the domestic system can't produce frontier work.
- **Returnees** (people who went abroad and came back) are lumped into the "Australia" group here. GlobSci says 70.8% of Australian scientists with international experience have returned.

## Suggested use
- **"Consequences" (brain drain):** if retained, reframe from volume ("3 lost for 1") to **who** leaves and how they perform:
  - the prize split (3/3 Nobel and Fields; both Fields abroad);
  - Franzoni et al. (published) for the mover's advantage.
  - Present the ORCID analysis only as your own indicative check, with the method stated, or omit it.
- **"The fix" (AARPA as pull factor, files 18–19):** the higher performance abroad is consistent with better opportunities there, but it doesn't prove AARPA would capture them.

## Gaps
- **Novelty:** not measured. It would need paper-level novelty or disruption scores (e.g. CD index from SciSciNet, or atypical reference combinations à la Uzzi et al. 2013) linked to these authors. That is a much bigger job, which I can do if wanted.
- **True 50-year coverage:** it would need a different frame, e.g. Australian university alumni records, *Who's Who in Australia*, or Academy fellow biographies.
- **Pre-departure performance** (e.g. PhD-era citations) to control for selection. This is feasible with OpenAlex yearly data if you want a stronger version.
