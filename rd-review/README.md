# Australian R&D review: ARPA, DARPA, ARIA and moonshot proposals

Reproducible analysis of the **392 published submissions** to the Australian Government's *Strategic Examination of Research and Development* discussion-paper consultation.

[Original consultation and published submissions](https://app.converlens.com/industry/strategic-examination-rd-discussion-paper/submission/list)

The source corpus was downloaded on **11 November 2026**: 392 full responses and 328 attachments. Analysis and qualitative review were conducted on 11–12 November 2026. This is an independent analysis, not a government publication.

## Results

| Measure | Submissions | Share of 392 |
|---|---:|---:|
| Mention ARPA, DARPA or ARIA by acronym | 23 | 5.9% |
| Mention ARPA | 4 | 1.0% |
| Mention DARPA | 20 | 5.1% |
| Mention ARIA | 4 | 1.0% |
| Explicitly propose a new Australian ARPA/ARIA-style body, under the narrow coding definition | 3 | 0.8% |
| Broad functional proposals for new, expanded or redesigned high-risk or mission-oriented arrangements | 72 | 18.4% |

The broad qualitative classification comprises 3 explicit ARPA-style bodies, 10 other institutional or operating models, and 59 funding programs or mechanisms. Each submission appears once in that total. These are different measures: **72 is not a count of submissions calling for a new agency or endorsing an independent AARPA.**

The broader category includes mission-led centres, reforms to existing institutions, program-manager roles, high-risk grants, challenge competitions, investment funds and procurement approaches. Some concern discovery research; others concern translation or scale-up. It is an identified minimum from a broad screen, not an official or independently validated statistic.

[Full results and the 72 classified proposals](REPORT.md)

## Published data

- [All 392 submissions and acronym counts](data/submissions.csv)
- [Numerical summary](data/summary.json)
- [Acronym matches, terms and source filenames](data/acronym-matches.json)
- [Broad functional classification: 72 submissions](data/broad-proposals.json)
- [Narrow agency classification and borderline exclusions](data/explicit-agency-proposals.json)
- [Institutional evidence and counterexamples](data/institutional-evidence.json)
- [Source manifest with public record links and attachment filenames](data/source-manifest.json)

Full submissions, contact information within them, cached signed download URLs and lengthy extracted quotations are not republished here. The manifest links back to the public source. Original documents remain subject to their respective copyright and publication conditions. Internal submission and file IDs, signed URLs, attachment hashes, and original documents are excluded from the public-safe export.

## Method and limitations

**Acronyms:** full response text and attachments were searched case-insensitively for whole-word ARPA, DARPA and ARIA after Unicode normalization and removal of format-control characters. Hyphenated forms such as ARPA-E count. DARPA does not also count as ARPA. A submission counts once per term, regardless of occurrence count. The combined count deduplicates submissions. References and URLs count; an investor spreadsheet can therefore produce a match. Occurrence counts can repeat text appearing both in a response and its attachment.

**Full names:** a separate thematic search also included AARPA, IARPA and full agency names, identifying 25 submissions (6.4%). This remains a mention count, not a measure of endorsement.

**Qualitative coding:** expanded searches screened 189 candidate submissions using terms covering named agencies, moonshots, national missions, grand challenges, high-risk research, blue-sky work, fail-fast approaches and related models. Relevant passages were reviewed and 72 broad proposals recorded. The explicit decisions, evidence locators and interpretations are in `scripts/code_broad_proposals.py`. Broad inclusion covers introducing, expanding or substantially redesigning a relevant institution or funding/delivery mechanism. Generic funding requests, incidental mentions and coordination alone were excluded. Borderline and adjacent models remain in the deliberately broad set and are described in the table.

This was **AI-assisted screening and qualitative review**, not an independently double-coded content analysis. Classification boundaries involve judgment. The coding does not establish motives, opposition to reform, willingness to reallocate budgets, or the merits of a particular AARPA design. Suggested corrections can identify a submission number and the relevant source passage.

**Extraction:** PDF text used Poppler; DOCX and XLSX used standard-library XML parsing; legacy DOC used macOS `textutil`. Four PDFs with little/no extractable text were processed with Apple Vision OCR. There were no unresolved extraction errors in the saved run, but that does not guarantee perfect recognition, especially for mixed scanned/text PDFs, tables or unusual layouts.

**Scope:** the panel received 471 submissions; 79 were unpublished and cannot be assessed. Published submissions are self-selected, not a representative survey. Counts are unweighted by organisation size or funding. Submissions can overlap in authorship or endorse the same proposal. The 72 submissions do not represent 72 distinct policy ideas.

## Check the included snapshot

From this directory, run `python3 scripts/validate_public.py`. This checks the published 392-record snapshot, 23 acronym matches, 72 broad proposal classifications, and attachment manifest. It does not download documents or independently redo the qualitative coding.

## Reproduce

Python 3.10+, `curl`, and Poppler's `pdftotext` are required. Complete reproduction of this snapshot also requires macOS `textutil`, Swift, PDFKit and Apple Vision for the legacy Word document and scanned PDFs. No third-party Python packages are required.

On macOS with Xcode command-line tools and Homebrew:

```sh
brew install poppler
swiftc scripts/ocr.swift -o bin/converlens-ocr
python3 scripts/analyse.py
python3 scripts/thematic_scan.py
python3 scripts/broad_search.py
python3 scripts/code_broad_proposals.py
python3 scripts/build_evidence.py
python3 scripts/export_public.py
python3 scripts/validate_public.py
```

Downloads, full extracted text, signed links and intermediate evidence stay in the gitignored `.cache/` directory. The downloader uses six workers and reuses cached inputs. A fresh run depends on the continued availability of the source API and may differ if the consultation changes. Use a separate checkout or move `.cache/` aside to refresh all downloads. Set `CONVERLENS_OCR` to use a differently located OCR executable.

`scripts/export_public.py` creates the small, publication-safe `data/` snapshot. `scripts/validate_public.py` checks its internal consistency without downloading source documents. Qualitative coding is reproducible from the saved analyst decisions; the scripts do not independently infer those judgments.

## Code and source rights

The original code is MIT licensed. This does not grant rights over third-party submissions or attachments. Public tables preserve attribution and source links; interpretations are this project's analysis and should be checked against the originals before quotation or publication.
