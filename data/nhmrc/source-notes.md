# NHMRC Investigator Grant outcomes: provenance

Research note: [`research/02-career-stage-and-funding.md`](../../research/02-career-stage-and-funding.md).

## Sources

| Source | Rounds used | What |
|---|---|---|
| AAMRI (2024), [*2023 NHMRC grant outcomes for the medical research sector*](https://aamri.org.au/wp-content/uploads/2024/07/AAMRI-Analysis-2023-NHMRC-outcomes-for-MRI-sector.pdf) | 2019, 2020, 2021, 2023 | Table 2 national columns; Table 3 (2023 funding by level) |
| AAMRI (2025), [*2024 NHMRC grant outcomes for the medical research sector*](https://aamri.org.au/wp-content/uploads/2025/12/AAMRI-Analysis-2024-NHMRC-outcomes-FINAL.pdf) | 2021, 2023, 2024 | Table 2 national columns; Table 3 (2024 funding by level) |
| NHMRC (2022), [*Investigator Grants 2022 Outcomes Factsheet*](https://www.nhmrc.gov.au/sites/default/files/documents/attachments/Investigator_Grants_2022_Outcomes_Factsheet_updated%20(1)_0.pdf) | 2019–2022 | Table 2, statistics by leadership level |
| NHMRC (2025), [*2025 Investigator Grants Outcomes snapshot*](https://www.nhmrc.gov.au/file/23228/download?token=yT1C7d_Q) | 2025 | Bar chart "Applications submitted and grants awarded by gender" |
| NHMRC, "Summary of results" workbooks, one per round (committed in `raw/`; URLs and checksums in `workbook_sources.csv`) | 2019–2025 | "Investigator Grants" sheet: applications, funded and **funding awarded** by level (2019: Leadership levels combined). "Summary - Gender and Age" sheet: mean age of funded lead investigators by level (2019–2021 only) |

## Checks

The 2019, 2020, 2021 and 2023 rounds each appear in two independent tables (2019–2021 in both an AAMRI report and the NHMRC factsheet). The build script stops if any two disagree; none do. The 2022 and 2024 rounds come from one source each. It also checks every printed funded rate against funded ÷ applications. Level totals match the scheme totals: 1,416 applications and 225 grants in 2022, and 229 grants in 2024.

**NHMRC's own workbooks give a further independent check on every round from 2019 to 2025.**
- For 2019 the check is against their combined Leadership total.
- Every count agrees, so every round now rests on at least two sources.
- The workbooks also supply `funding_awarded_aud`. For 2023 and 2024 these figures match AAMRI's Table 3 to the dollar.

## The 2025 round

NHMRC published the 2025 level breakdown only as a bar chart, labelled with counts by gender. `nhmrc_2025_snapshot_transcribed.csv` copies those labels. The labels are also in the PDF's text layer. The build checks the transcription against the snapshot's printed figures:
- total applications (1,715) and grants (229);
- each level's printed share of grants awarded (EL1 33.2%, EL2 19.2%, L1 13.5%, L2 14.0%, L3 20.1%).

Those printed percentages are **shares of grants**, not success rates. Don't plot them as success rates.

## Retrieval

NHMRC's site refuses automated downloads, and timed out entirely from this environment in December 2026. Instead, `fetch_sources.sh` gets:
- the AAMRI PDFs, directly;
- the two NHMRC PDFs, from Internet Archive captures of their original URLs.

It then checks everything against pinned checksums.
- The archived 2022 factsheet (captured 15 Aug 2026) is byte-different from the browser-saved copy first used, but yields identical Table 2 values. Both checksums are pinned.
- The NHMRC workbooks were also taken from Internet Archive captures. They are committed in `raw/` under NHMRC's CC BY 4.0 website licence.
- The PDFs are not redistributed.

## Round labels

`round` is NHMRC's own label (its workbooks call it "Application Year"). Each round is announced in that year, and its grants start the following January:

| Round | Announced | Grants start |
|---|---|---|
| 2019 | 29 Aug 2019 | following January |
| 2020 | 20 May 2020 | following January |
| 2021 | 14 Sep 2021 | following January |
| 2022 | 12 Oct 2022 | following January |
| 2023 | 15 Dec 2023 | following January |
| 2024 | 2 May 2024 | following January |
| 2025 | 24 Feb 2025 | 1 Jan 2026 |

All announcement dates come from the workbooks. The 2025 start date is confirmed by the workbook's "Grant Start Date" column; the others are inferred.

## Age of funded lead investigators

`cia_average_age.csv` is from the "Summary - Gender and Age" sheets. NHMRC published mean CIA age by level only for the 2019, 2020 and 2021 rounds; later workbooks report gender only.

| Round | L3 | L2 | L1 | EL2 | EL1 | All levels |
|---|---|---|---|---|---|---|
| 2020 | 60.8 | 55.2 | 47.7 | 42.5 | 36.9 | 46.4 |
| 2021 | 59.6 | 51.6 | 44.8 | 40.1 | 35.7 | 44.3 |

In 2019, the combined Leadership group averaged 55.9, EL2 41.0 and EL1 36.9. These are means for funded investigators only; NHMRC publishes no distribution and no data for applicants.

## Not available

- **NHMRC BC2 evaluation report (2026)**, the source of the claim that early-career researchers' share of funded researchers has been "in almost continual decline since 2000": the report was not reachable (NHMRC site timed out, no Internet Archive capture). **Unverified.**
- **NHMRC's 2000–2018 summary tables** (`summary-tables-2000-2018.xlsx`, archived) break expenditure down by grant type, state, sector and research area, but not by career stage or age. They can't substitute for BC2.

## Interpretation

The funded rate is funded ÷ applications. These comparisons are descriptive. Levels differ in eligibility, applicant pool, budget and grant design, and an applicant chooses which level to apply at. The gap between levels does not by itself show that reviewers are biased.

The superseded hand-entered version of this table (2021, 2023 and 2024 only) is in the git history, at commit `d6f7559`.
