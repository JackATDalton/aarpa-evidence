# Data guide

## NHMRC Investigator Grant outcomes

`nhmrc/investigator_outcomes.csv` has applications, funded counts, funded rate and (for 2023–24) funding awarded, by round and grant level. It covers every round from 2019 to 2025. `nhmrc/career_stage_summary.csv` compares each level with early-career researchers. Both files are generated from the AAMRI and NHMRC source documents by `nhmrc/build_investigator_outcomes.py`; see `nhmrc/README.md`. Percentages are percentage points (23.4 means 23.4%). Dollar amounts are nominal AUD.

The 2025 round was transcribed from a chart and checked against the snapshot's printed totals. See `nhmrc/source-notes.md`.

## Australian Government R&D support

`rd-spend/sri_support.csv` is the headline SRI support series (financial year, nominal support, support as a share of GDP, and real change where available). `rd-spend/source-notes.md` explains why SRI total support differs from government-sector R&D performance and notes revisions/estimation caveats. The underlying annual SRI spreadsheets should be cited alongside any derived chart.

## SERD consultation

See `../rd-review/README.md`. The public-safe exports include one row per published submission, source URLs, code classifications, and the source manifest. The 79 unpublished submissions are not included.

## Inventor mobility

See `inventor-mobility/README.md` for the 1981–2020 window series, 2001–10 WIPO records, sources, definitions, and replication instructions. It includes ready-to-plot CSV outputs. The PatentsView input archives are large and excluded; a pinned download/checksum script is provided.
