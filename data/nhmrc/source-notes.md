# NHMRC Investigator Grant outcomes: provenance

Research note: [`research/02-career-stage-and-funding.md`](../../research/02-career-stage-and-funding.md).

## Sources

The national ("Total for Investigator Grant Scheme") columns are taken from NHMRC's figures as tabulated by the Association of Australian Medical Research Institutes (AAMRI):

| Report | Rounds used | Tables |
|---|---|---|
| AAMRI (2024), [*2023 NHMRC grant outcomes for the medical research sector*](https://aamri.org.au/wp-content/uploads/2024/07/AAMRI-Analysis-2023-NHMRC-outcomes-for-MRI-sector.pdf) | 2019, 2020, 2021, 2023 | Table 2 (applications and funded by level), Table 3 (2023 funding by level) |
| AAMRI (2025), [*2024 NHMRC grant outcomes for the medical research sector*](https://aamri.org.au/wp-content/uploads/2025/12/AAMRI-Analysis-2024-NHMRC-outcomes-FINAL.pdf) | 2021, 2023, 2024 | Table 2, Table 3 (2024 funding by level) |

The 2021 and 2023 rounds appear in both reports. The build script checks that they match, which they do. It also checks every printed funded rate against funded ÷ applications. Level totals match the scheme totals, for example 229 grants in 2024.

AAMRI is a sector peak body, not the primary source. NHMRC's own outcome files are at <https://www.nhmrc.gov.au/funding/data-research/outcomes>.

## Coverage gaps

- **2022 round:** not in either AAMRI report. Source: NHMRC, [Investigator Grants 2022 Outcomes Factsheet](https://www.nhmrc.gov.au/sites/default/files/documents/attachments/Investigator_Grants_2022_Outcomes_Factsheet_updated%20(1)_0.pdf). The scheme-wide funded rate was 15.9% across 225 grants.
- **2025 round** (funding starts 2026): Source: NHMRC, [2025 Investigator Grants Outcomes snapshot](https://www.nhmrc.gov.au/file/23228/download?token=yT1C7d_Q). The scheme-wide funded rate was 13.4% across 1,715 applications. Be careful: the per-level percentages in NHMRC snapshots can be *shares of grants awarded*, not success rates. For example, in 2024, 79 of 230 grants (34.3%) went to EL1.

A missing round is not zero. Add rows to `investigator_outcomes.csv` only from a level-by-level table of applications and funded counts.

## Interpretation

The funded rate is funded ÷ applications. These comparisons are descriptive. Levels differ in eligibility, applicant pool, budget and grant design, and an applicant chooses which level to apply at. The gap between levels does not by itself show that reviewers are biased.

The superseded hand-entered version of this table (2021, 2023 and 2024 only) is in the git history, at commit `d6f7559`.
