# AARPA evidence and reproducible data

This repository collects Jack Dalton's research for **“The Australian research funding system cannot fix itself”** and chart-ready datasets relevant to its claims. It includes research notes, public NHMRC outcome data, Australian Government R&D support series, and a reproducible analysis of the published submissions to the 2025 Strategic Examination of Research and Development (SERD) discussion paper.

The repository preserves exploratory and verification notes. Those notes are not the essay and should not be treated as official findings. Data are supplied as CSV/JSON so readers can build their own figures.

## Key findings represented in data

- **NHMRC career stage:** in the 2019–2024 Investigator Grant rounds (2022 not yet included), the most senior level (L3) was funded at 33% of applications against 13% for early-career researchers (2.6×). The ratio ranged from 1.8× to 4.3× by year. Mid-career L1 applicants had the lowest rate of any level.
- **Inventor mobility:** the share of Australian-origin inventors patenting abroad doubled from 6.7% (1981–90) to 13.4% (2011–20), with about 60% of them in the US.
- **Australian Government R&D support:** the SRI series distinguishes support for R&D from R&D performed by government organisations. These are different measures and must not be conflated.
- **SERD submissions:** independent analysis of 392 published submissions found 23 that mention ARPA, DARPA, or ARIA by acronym. A separate broad qualitative screen identified 72 submissions with relevant high-risk or mission-oriented proposals. These are unweighted counts, not public opinion or endorsement rates.

## For editors: figures for the essay

[`CLAIMS.md`](CLAIMS.md) lists each claim in the essay based on the author's own analysis. For each one it gives the data, a draft figure (`figures/*.png`, `*.svg`) and wording the data supports. Chart-ready CSVs are in `figures/data/`. To regenerate the figures, run `python3 -I figures/make_figures.py` (needs matplotlib).

## Quick start

The easiest route to figures is to load the CSV files in R, Python, Excel, or another analysis tool. For example:

```python
import pandas as pd
nhmrc = pd.read_csv("data/nhmrc/investigator_outcomes.csv")
fig1 = pd.read_csv("figures/data/fig1_nhmrc_success_by_level.csv")
fig2 = pd.read_csv("figures/data/fig2_inventors_abroad.csv")
rd = pd.read_csv("data/rd-spend/sri_support.csv")
```

See `data/README.md` for field definitions, units, source links, and cautions. Reproduction of the SERD analysis is described in `rd-review/README.md`.

## Layout

- `research/`: the AARPA essay research index and 26 topic notes, plus relevant analysis code and data documentation.
- `CLAIMS.md`: the essay's own-analysis claims mapped to data and figures.
- `figures/`: draft figures, chart-ready CSVs and the script that makes them.
- `data/nhmrc/`: Investigator Grant outcomes by level for 2019–2024, rebuilt from the source PDFs by `build_investigator_outcomes.py`.
- `data/rd-spend/`: R&D support series and source files/links where available.
- `data/inventor-mobility/`: machine-readable outputs and a reproducible pipeline for the WIPO and PatentsView inventor-mobility claims.
- `rd-review/`: reproducible SERD published-submission analysis and public-safe data exports.

Third-party submissions and their full text are not redistributed here. The SERD data links to the public consultation records. Source documents remain subject to their respective rights and publication conditions.

## License and attribution

Original research notes and code are © their respective authors; code/data licenses are specified in each subproject. Government and third-party source data may have separate terms. Attribution and links are retained in the data dictionary and manifests. See [LICENSE](LICENSE).
