# Data guide

## NHMRC Investigator Grant outcomes

`nhmrc/investigator_outcomes.csv` is a normalized table of applications, awards, success rate, and amount by grant level and round/year, using the published NHMRC outcomes data and the AAMRI analysis as the supplied inputs. It is designed for direct plotting. `nhmrc/source-notes.md` records provenance and interpretation. Percentages are expressed as percentage points (e.g. 23.4 means 23.4%). Dollar amounts are nominal Australian dollars unless otherwise stated.

The source research notes have uneven year coverage. A missing year or grant level means no verified observation is included; it is not zero. Do not describe it as a complete 2019–2026 panel without adding and documenting the missing source years.

## Australian Government R&D support

`rd-spend/sri_support.csv` is the headline SRI support series (financial year, nominal support, support as a share of GDP, and real change where available). `rd-spend/source-notes.md` explains why SRI total support differs from government-sector R&D performance and notes revisions/estimation caveats. The underlying annual SRI spreadsheets should be cited alongside any derived chart.

## SERD consultation

See `../rd-review/README.md`. The public-safe exports include one row per published submission, source URLs, code classifications, and the source manifest. The 79 unpublished submissions are not included.

## Inventor mobility

See `inventor-mobility/README.md` for the 1981–2020 window series, 2001–10 WIPO records, sources, definitions, and replication instructions. It includes ready-to-plot CSV outputs. The PatentsView input archives are large and excluded; a pinned download/checksum script is provided.
