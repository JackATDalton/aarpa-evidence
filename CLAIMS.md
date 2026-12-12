# Essay claims based on the author's own analysis

Essay: *The Australian research funding system cannot fix itself* (draft of 8 December 2026).

The essay makes two claims based on the author's own analysis. For each one, this file gives the sentence as written, the data behind it, a draft figure, and wording the data supports. Editors can restyle the figures from the CSVs in `figures/data/` with any charting tool, or regenerate them with:

```sh
python3 -I figures/make_figures.py
```

All other figures in the essay cite published sources. They are not covered here.

---

## Claim 1: NHMRC funding by career stage (paragraph 17)

> My own analysis of NHMRC data from 2019-2026 showed that senior researchers are funded at roughly double the rate of junior scientists.

**Figure:** `figures/fig1_nhmrc_success_by_level.png` / `.svg`
**Chart data:** `figures/data/fig1_nhmrc_success_by_level.csv`
**Full data:** `data/nhmrc/investigator_outcomes.csv` (round × level) and `data/nhmrc/career_stage_summary.csv` (senior vs early-career ratios)
**Rebuild from source:** `data/nhmrc/README.md`

### What the data shows

These are NHMRC Investigator Grant national outcomes for every round from 2019 to 2025. The 2025 round funds grants starting in 2026.

| Round | Early career (EL1+EL2) | Leadership 1 | Leadership 2 | Leadership 3 | L3 ÷ early career |
|---|---|---|---|---|---|
| 2019 | 11.8% | 7.3% | 20.5% | 45.7% | 3.9× |
| 2020 | 11.5% | 9.2% | 16.7% | 48.9% | 4.3× |
| 2021 | 14.4% | 8.8% | 12.4% | 33.6% | 2.3× |
| 2022 | 15.1% | 10.2% | 17.8% | 27.3% | 1.8× |
| 2023 | 12.9% | 10.5% | 17.6% | 26.2% | 2.0× |
| 2024 | 13.1% | 10.4% | 14.2% | 23.4% | 1.8× |
| 2025 | 12.1% | 9.4% | 14.5% | 26.6% | 2.2× |
| **Pooled** | **12.9%** | **9.2%** | **16.1%** | **31.2%** | **2.4×** |

### Notes on the sentence as written

1. **Years:** say "the 2019 to 2025 funding rounds". "2019–2026" is defensible only if it is explained that the 2025 round funds grants starting in 2026.
2. **"Roughly double" is accurate, and cautious.** From 2022 onwards the most senior level (L3) was funded at 1.8–2.2 times the early-career rate. In 2019–20 it was about 4 times, and pooled across all rounds it is 2.4 times.
3. **"Senior" has to mean Leadership 3.** Mid-career Leadership 1 applicants have the *lowest* success rate of any level, below early-career applicants. Leadership 2 is only about 1.3 times the early-career rate. The pattern is a premium at the top level, not a steady rise with seniority.
4. **This is descriptive only.** Levels have different eligibility rules, budgets and applicant pools, so the gap does not by itself show that reviewers are biased.
5. **Money and age (supporting data, from NHMRC's own workbooks):**
   - Leadership levels (L1–L3) received 67–74% of Investigator Grant funding in every round from 2019 to 2025.
   - L3 alone received 24–34% of the money for 16–20% of grants (2020–2025).
   - Funded L3 lead investigators averaged about 60 years old, against about 36–37 for EL1. This is from the 2019–2021 rounds, the only rounds with published age.
   - See `data/nhmrc/investigator_totals.csv` and `data/nhmrc/cia_average_age.csv`.

### Suggested wording

> My own analysis of NHMRC Investigator Grant rounds from 2019 to 2025 found that the most senior researchers were funded at more than double the rate of early-career researchers: 31% against 13% of applications.

---

## Claim 2: Australian inventors patenting abroad (paragraph 21)

> My own analysis of patent data up to 2020 found that the share of Australian inventors patenting abroad roughly doubled from 6.7% to 14.9% between 1981 and 2020, with 60% of those being in the US.

**Figure:** `figures/fig2_inventors_abroad.png` / `.svg`
**Chart data:** `figures/data/fig2_inventors_abroad.csv`
**Full data and pipeline:** `data/inventor-mobility/` (see its README; inputs are USPTO PatentsView, May 2025 release)

### What the data shows

| Window | Australian-origin inventors patenting abroad | Share of those in the US |
|---|---|---|
| 1981–1990 | 6.7% | 53.5% |
| 1991–2000 | 9.6% | 64.1% |
| 2001–2010 | 10.6% | 60.5% |
| 2011–2020 | 13.4% | 59.1% |
| 2016–2020 (half-decade) | 14.9% | 60.0% |

### Problem with the sentence as written

The sentence compares a ten-year window (1981–90, 6.7%) with a five-year window (2016–20, 14.9%). Using the same decade-long window at both ends, the share rose from 6.7% to 13.4%, which is still a doubling.

### Suggested wording

> My own analysis of US patent data found that the share of Australian inventors patenting abroad doubled, from 6.7% in the 1980s to 13.4% in 2011–20, with around 60% of them in the US.

Caveat to keep in any figure note: "Australian-origin" is a proxy. It means an inventor's first patent listed an Australian address. The analysis is unpublished and has not been peer-reviewed.

---

## Open items

- **Chart placeholder in paragraph 27** (DARPA funding by performer type compared with Australian research funds) has no dataset in this repository yet.
