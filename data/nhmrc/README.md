# NHMRC Investigator Grants by career stage

Data for essay claim 1 (see [`CLAIMS.md`](../../CLAIMS.md)).

## Files

- `investigator_outcomes.csv`: one row per round × level. Columns:
  - `round`: NHMRC round year
  - `level`: EL1, EL2, L1, L2 or L3
  - `career_stage`
  - `applications`, `funded`
  - `funded_rate_percent`: funded ÷ applications
  - `funding_awarded_aud`: nominal AUD, only for 2023 and 2024
  - `source`
- `career_stage_summary.csv`: funded rates for early-career (EL1+EL2 pooled), L1, L2 and L3, plus each group's ratio to the early-career rate. Given per round and pooled across all rounds.
- `fetch_sources.sh`: downloads the two AAMRI source PDFs and checks their SHA-256 checksums.
- `build_investigator_outcomes.py`: extracts the national columns from the PDFs and writes both CSVs.
- `source-notes.md`: sources, coverage gaps and caveats.

## Rebuild

From this directory:

```sh
bash fetch_sources.sh /tmp/nhmrc-sources
python3 -I build_investigator_outcomes.py /tmp/nhmrc-sources .
```

Requirements: `bash`, `curl`, `shasum`, Python 3.9+ and `pdftotext` from poppler (`brew install poppler` or `apt install poppler-utils`). No Python packages are needed. The script stops with an error if the two reports disagree on a shared round, or if a printed rate doesn't match funded ÷ applications.

The source PDFs belong to AAMRI and are not redistributed here.
