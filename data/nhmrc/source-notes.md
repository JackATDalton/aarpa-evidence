# NHMRC Investigator Grant outcomes: provenance

Research note: [`research/02-career-stage-and-funding.md`](../../research/02-career-stage-and-funding.md).

## Sources

| Source | Rounds used | What |
|---|---|---|
| AAMRI (2024), [*2023 NHMRC grant outcomes for the medical research sector*](https://aamri.org.au/wp-content/uploads/2024/07/AAMRI-Analysis-2023-NHMRC-outcomes-for-MRI-sector.pdf) | 2019, 2020, 2021, 2023 | Table 2 national columns; Table 3 (2023 funding by level) |
| AAMRI (2025), [*2024 NHMRC grant outcomes for the medical research sector*](https://aamri.org.au/wp-content/uploads/2025/12/AAMRI-Analysis-2024-NHMRC-outcomes-FINAL.pdf) | 2021, 2023, 2024 | Table 2 national columns; Table 3 (2024 funding by level) |
| NHMRC (2022), [*Investigator Grants 2022 Outcomes Factsheet*](https://www.nhmrc.gov.au/sites/default/files/documents/attachments/Investigator_Grants_2022_Outcomes_Factsheet_updated%20(1)_0.pdf) | 2019–2022 | Table 2, statistics by leadership level |
| NHMRC (2025), [*2025 Investigator Grants Outcomes snapshot*](https://www.nhmrc.gov.au/file/23228/download?token=yT1C7d_Q) | 2025 | Bar chart "Applications submitted and grants awarded by gender" |

## Checks

The 2019, 2020, 2021 and 2023 rounds each appear in two independent tables (2019–2021 in both an AAMRI report and the NHMRC factsheet). The build script stops if any two disagree; none do. The 2022 and 2024 rounds come from one source each. It also checks every printed funded rate against funded ÷ applications. Level totals match the scheme totals: 1,416 applications and 225 grants in 2022, and 229 grants in 2024.

## The 2025 round

NHMRC published the 2025 level breakdown only as a bar chart, labelled with counts by gender. `nhmrc_2025_snapshot_transcribed.csv` copies those labels. The labels are also in the PDF's text layer. The build checks the transcription against the snapshot's printed figures:
- total applications (1,715) and grants (229);
- each level's printed share of grants awarded (EL1 33.2%, EL2 19.2%, L1 13.5%, L2 14.0%, L3 20.1%).

Those printed percentages are **shares of grants**, not success rates. Don't plot them as success rates.

## Retrieval

AAMRI's PDFs download with `fetch_sources.sh`. NHMRC's site refuses automated downloads, so the two NHMRC PDFs have to be saved by hand from a browser. The script then checks them against pinned checksums. None of the source PDFs are redistributed here.

## Interpretation

The funded rate is funded ÷ applications. These comparisons are descriptive. Levels differ in eligibility, applicant pool, budget and grant design, and an applicant chooses which level to apply at. The gap between levels does not by itself show that reviewers are biased.

The superseded hand-entered version of this table (2021, 2023 and 2024 only) is in the git history, at commit `d6f7559`.
