# AARPA evidence and reproducible data

This repository collects Jack Dalton's research for **“The Australian research funding system cannot fix itself”** and chart-ready datasets relevant to its claims. It includes research notes, public NHMRC outcome data, Australian Government R&D support series, and a reproducible analysis of the published submissions to the 2025 Strategic Examination of Research and Development (SERD) discussion paper.

The repository preserves exploratory and verification notes. Those notes are not the essay and should not be treated as official findings. Data are supplied as CSV/JSON so readers can build their own figures.

## Key findings represented in data

- **NHMRC career stage:** Investigator Grant outcomes show higher success rates at the most senior level in some years. The supplied outcomes are based on published NHMRC/AAMRI files; see the data dictionary for coverage and limitations. The dataset ends where source data are available and does not imply complete 2019–2026 coverage.
- **Australian Government R&D support:** the SRI series distinguishes support for R&D from R&D performed by government organisations. These are different measures and must not be conflated.
- **SERD submissions:** independent analysis of 392 published submissions found 23 that mention ARPA, DARPA, or ARIA by acronym. A separate broad qualitative screen identified 72 submissions with relevant high-risk or mission-oriented proposals. These are unweighted counts, not public opinion or endorsement rates.

## Quick start

The easiest route to figures is to load the CSV files in R, Python, Excel, or another analysis tool. For example:

```python
import pandas as pd
nhmrc = pd.read_csv("data/nhmrc/investigator_outcomes.csv")
rd = pd.read_csv("data/rd-spend/sri_support.csv")
```

See `data/README.md` for field definitions, units, source links, and cautions. Reproduction of the SERD analysis is described in `rd-review/README.md`.

## Layout

- `research/`: the AARPA essay research index and 26 topic notes, plus relevant analysis code and data documentation.
- `data/nhmrc/`: normalized career-stage outcomes and grant amounts with sources.
- `data/rd-spend/`: R&D support series and source files/links where available.
- `data/inventor-mobility/`: machine-readable outputs and a reproducible pipeline for the WIPO and PatentsView inventor-mobility claims.
- `rd-review/`: reproducible SERD published-submission analysis and public-safe data exports.

Third-party submissions and their full text are not redistributed here. The SERD data links to the public consultation records. Source documents remain subject to their respective rights and publication conditions.

## License and attribution

Original research notes and code are © their respective authors; code/data licenses are specified in each subproject. Government and third-party source data may have separate terms. Attribution and links are retained in the data dictionary and manifests. See [LICENSE](LICENSE).
