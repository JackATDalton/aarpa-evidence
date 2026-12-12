# Australian inventor mobility data

This folder contains the raw output tables and analysis script for the inventor-mobility claim in `research/26-inventor-brain-drain.md`.

## Main figures

- Australian-origin inventors patenting abroad: 6.74% (1981–90), 13.43% (2011–20), and 14.86% (2016–20).
- Share of that diaspora located in the US: 53.5%, 59.1%, and 60.0%, respectively.
- WIPO's PCT-based 2001–10 counts: 5,631 Australian inventor-patent records abroad and 4,427 foreign inventor-patent records in Australia, a net outflow of 1,204 records. These are records, not people.

The user's draft paired the 1981–90 value with 2016–20 as “between 1981 and 2020.” For a consistent decade comparison, use 2011–20 (13.43%). If using the 14.86% endpoint, label it 2016–20 explicitly.

## Files

- `out/windows.csv`: window-level rates and counts. This is the main figure source.
- `out/moves_by_year.csv`: annual gross inventor address changes between Australia and other countries.
- `out/out_destinations.csv`: destination totals by period.
- `out/productivity.csv`: inventor patent-count descriptive statistics; see strong selection caveat in the research note.
- `out/meta.json`, `out/run_log.txt`: run metadata and log.
- `wipo_2013.csv`: the cited WIPO table counts transcribed into a small machine-readable file.
- `inventor_mobility.py`: pure-Python pipeline for generating the output tables from the three PatentsView release inputs.
- `fetch_data.sh`, `checksums.sha256`: retrieve and verify the pinned input archives.

## Reproduce

From this directory:

```sh
bash fetch_data.sh /tmp/patentsview-inputs
python3 -I inventor_mobility.py /tmp/patentsview-inputs out-rebuilt
```

The three source archives total about 753 MB. They are not bundled in this Git repository; the retrieval script downloads the pinned May 2025 Internet Archive captures and verifies their SHA-256 checksums. It uses the US granted-patent dataset, dated by US application filing date. The data and method limitations are described in the accompanying research note and upstream README.
