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

These are NHMRC Investigator Grant national outcomes for the 2019, 2020, 2021, 2023 and 2024 rounds. The figures are taken from NHMRC's tables as reproduced by AAMRI.

| Round | Early career (EL1+EL2) | Leadership 1 | Leadership 2 | Leadership 3 | L3 ÷ early career |
|---|---|---|---|---|---|
| 2019 | 11.8% | 7.3% | 20.5% | 45.7% | 3.9× |
| 2020 | 11.5% | 9.2% | 16.7% | 48.9% | 4.3× |
| 2021 | 14.4% | 8.8% | 12.4% | 33.6% | 2.3× |
| 2023 | 12.9% | 10.5% | 17.6% | 26.2% | 2.0× |
| 2024 | 13.1% | 10.4% | 14.2% | 23.4% | 1.8× |
| **Pooled** | **12.7%** | **9.0%** | **16.1%** | **33.3%** | **2.6×** |

### Problems with the sentence as written

1. **The years don't match.** The data covers rounds 2019–2024, and 2022 is missing. The 2022 and 2025 round tables are only in NHMRC's own PDFs, which have not been added yet (see "Open items"). Until they are, "2019–2026" overstates the coverage.
2. **"Roughly double" is the low end.** The most senior level (L3) was funded at 1.8–4.3 times the early-career rate, or 2.6 times pooled. The gap has narrowed from about 4× in 2019–20 to about 2× in 2023–24.
3. **"Senior" has to mean Leadership 3.** Mid-career Leadership 1 applicants have the *lowest* success rate of any level, below early-career applicants. Leadership 2 is only about 1.3 times the early-career rate. The pattern is a premium at the top level, not a steady rise with seniority.
4. **This is descriptive only.** Levels have different eligibility rules, budgets and applicant pools, so the gap does not by itself show that reviewers are biased.

### Suggested wording

> My own analysis of NHMRC Investigator Grant outcomes from 2019 to 2024 found that the most senior researchers were funded at more than double the rate of early-career researchers: 33% against 13% of applications.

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

- **Add the 2022 and 2025 NHMRC rounds.** The level-by-level tables are in NHMRC's [2022 Investigator Grants outcomes factsheet](https://www.nhmrc.gov.au/sites/default/files/documents/attachments/Investigator_Grants_2022_Outcomes_Factsheet_updated%20(1)_0.pdf) and [2025 outcomes snapshot](https://www.nhmrc.gov.au/file/23228/download?token=yT1C7d_Q). These were not retrieved. Once they are added to `data/nhmrc/investigator_outcomes.csv`, rerun `figures/make_figures.py`. Note that the 2025 round funds grants starting in 2026, which may be what "2019–2026" was meant to cover.
- **Chart placeholder in paragraph 27** (DARPA funding by performer type compared with Australian research funds) has no dataset in this repository yet.
