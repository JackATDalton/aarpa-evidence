# NHMRC Investigator Grants by career stage

Data for essay claim 1 (see [`CLAIMS.md`](../../CLAIMS.md)).

## Files

- **`investigator_outcomes.csv`**: one row per round × level, 2019–2025. Columns:
  - `round`: NHMRC's round label. For example, the 2024 round was announced on 2 May 2024 and the 2025 round on 24 February 2025 (dates from NHMRC's workbooks). It is not the year funding starts.
  - `level`: EL1, EL2, L1, L2 or L3.
  - `career_stage`.
  - `applications`, `funded`.
  - `funded_rate_percent`: funded ÷ applications.
  - `funding_awarded_aud`: total committed over the life of the grants, nominal AUD, from NHMRC's workbooks. It is present for every round and level, **except 2019 L1, L2 and L3**: NHMRC's 2019 workbook reports those only as one combined Leadership total ($254.4m for 117 grants; see `workbook_outcomes.csv`).
  - `source`: every source that independently gives the same applications and funded counts.
- **`career_stage_summary.csv`**: funded rates for early-career (EL1+EL2 pooled), L1, L2 and L3, plus each group's ratio to the early-career rate. Given per round and pooled across all rounds.
- **`workbook_outcomes.csv`**: the round × level table as NHMRC's own "Summary of results" workbooks give it, including funding awarded, with 2019 L1–L3 as a single row.
- **`investigator_totals.csv`**: scheme totals per round (applications, funded, rate, funding), from the workbooks.
- **`cia_average_age.csv`**: mean age of **funded** lead investigators (CIA), by level and gender, from the workbooks' "Summary - Gender and Age" sheet. NHMRC published this only for the 2019, 2020 and 2021 rounds.
- **`raw/`**: NHMRC's "Summary of results" workbooks for each round, 2019–2025, unchanged. Their original URLs, Internet Archive captures and SHA-256 checksums are in `workbook_sources.csv`. They are redistributed under NHMRC's CC BY 4.0 website licence (© Commonwealth of Australia).
- **`nhmrc_2025_snapshot_transcribed.csv`**: 2025 applications and funded counts by level and gender, transcribed from the chart in NHMRC's 2025 snapshot.
- **`fetch_sources.sh`**:
  - downloads the AAMRI PDFs, and the two NHMRC PDFs from Internet Archive captures (NHMRC's own site blocks scripted downloads);
  - checks the PDFs and the committed workbooks against pinned SHA-256 checksums.
- **`extract_workbooks.py`**: reads the committed workbooks and writes `workbook_outcomes.csv`, `investigator_totals.csv` and `cia_average_age.csv`. It checks that the level rows sum to the scheme total in every round.
- **`build_investigator_outcomes.py`**:
  - extracts the national figures from the PDFs and adds the 2025 transcription;
  - cross-checks every round against every other source, including NHMRC's workbooks;
  - takes funding amounts from the workbooks;
  - writes `investigator_outcomes.csv` and `career_stage_summary.csv`.
- **`source-notes.md`**: sources, checks and caveats.

## Rebuild

From this directory:

```sh
bash fetch_sources.sh /tmp/nhmrc-sources
pip install openpyxl                      # only needed for extract_workbooks.py
python3 -I extract_workbooks.py           # optional: regenerates the committed workbook_outcomes.csv etc.
python3 -I build_investigator_outcomes.py /tmp/nhmrc-sources .
```

**Requirements:**
- `bash`, `curl`, `shasum`, Python 3.9+, and `pdftotext` from poppler (`brew install poppler` or `apt install poppler-utils`);
- `openpyxl` for `extract_workbooks.py` only.

**The build stops with an error if:**
- two sources disagree on a round;
- a printed rate doesn't match funded ÷ applications;
- the 2025 transcription doesn't match the snapshot's printed totals;
- an AAMRI funding figure differs from NHMRC's workbook by more than $1.

A rebuild from freshly downloaded sources on 12 December 2026 reproduced every committed CSV byte for byte. The AAMRI and NHMRC PDFs are not redistributed here; NHMRC's workbooks are, in `raw/`.
