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
- `nhmrc_2025_snapshot_transcribed.csv`: 2025 applications and funded counts by level and gender, transcribed from the chart in NHMRC's 2025 snapshot.
- `fetch_sources.sh`: downloads the AAMRI PDFs and checks all four source PDFs against SHA-256 checksums. The two NHMRC PDFs must be saved by hand, because NHMRC blocks scripted downloads; the script prints where to get them.
- `build_investigator_outcomes.py`: extracts the national figures from the PDFs, adds the 2025 transcription, cross-checks every round found in more than one source, and writes both CSVs.
- `source-notes.md`: sources, checks and caveats.

## Rebuild

From this directory:

```sh
bash fetch_sources.sh /tmp/nhmrc-sources
python3 -I build_investigator_outcomes.py /tmp/nhmrc-sources .
```

Requirements: `bash`, `curl`, `shasum`, Python 3.9+ and `pdftotext` from poppler (`brew install poppler` or `apt install poppler-utils`). No Python packages are needed. The script stops with an error if two sources disagree on a round, if a printed rate doesn't match funded ÷ applications, or if the 2025 transcription doesn't match the snapshot's printed totals.

The source PDFs are not redistributed here.
