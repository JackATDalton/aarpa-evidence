# Australian R&D review submission analysis

This subproject contains a public-safe snapshot and the scripts for an independent analysis of published submissions to the Australian Government’s 2025 Strategic Examination of Research and Development (SERD) discussion paper.

See [REPORT.md](REPORT.md) for the findings and limitations, [data/README.md](data/README.md) for exported files, and the consultation’s [published submissions](https://app.converlens.com/industry/strategic-examination-rd-discussion-paper/submission/list) for source records.

## Check the included snapshot

From this directory, run:

```sh
python3 scripts/validate_public.py
```

This checks internal consistency of the included 392-record snapshot, 23 acronym matches, 72 broad proposal classifications, and attachment manifest. It does not download source documents or independently redo the qualitative coding.

## Refresh and reproduce from published submissions

The 392 public responses were downloaded on 11 November 2026, with analysis reviewed on 11–12 November. A fresh reproduction requires Python 3.10+, `curl`, Poppler (`pdftotext`), Swift/Xcode command-line tools with PDFKit and Apple Vision (for scanned PDFs), and macOS `textutil` (for legacy DOC files). No third-party Python packages are required. From this directory on macOS with Homebrew:

```sh
brew install poppler
mkdir -p bin
swiftc scripts/ocr.swift -o bin/converlens-ocr
python3 scripts/analyse.py
python3 scripts/thematic_scan.py
python3 scripts/broad_search.py
python3 scripts/code_broad_proposals.py
python3 scripts/build_evidence.py
python3 scripts/export_public.py
python3 scripts/validate_public.py
```

`analyse.py` downloads the published response index, complete response JSON, attachments, and text extracts into local working directories. Later scripts screen/categorize the saved corpus and export the small public-safe snapshot. Cached source documents, full text, signed download links, and internal IDs should remain local and are excluded from version control. See the [main methods and caveats](README.md) from the original analysis, now preserved in [REPORT.md](REPORT.md) and the script comments.

The source service can change or remove records, so refreshed counts may differ. The analysis covers 392 published responses; 79 of the 471 received submissions were unpublished and are outside scope. Counts are unweighted and not representative survey results. Mentions do not establish support. Broad qualitative coding is judgment-based and not independently double-coded. Full submissions and attachments are not redistributed.

## Rights

Analysis code is MIT licensed. Third-party submissions and attachments retain their own rights. Public-safe exports retain source URLs and attribution where the source is not anonymous. The source manifest deliberately excludes internal file IDs, signed links, attachment hashes, and original submission content.
