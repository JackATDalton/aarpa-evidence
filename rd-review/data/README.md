# Public-safe data exports

- `submissions.csv` and `results.csv`: one row per published response, with public source URL and acronym flags.
- `summary.json`: aggregate counts.
- `acronym-matches.json`: matched submission numbers/respondent names and term indicators; source excerpts omitted.
- `broad-proposals.json`: qualitative classifications; lengthy evidence excerpts omitted.
- `explicit-agency-proposals.json`: narrow agency classifications.
- `institutional-evidence.json`: attributed evidence notes.
- `source-manifest.json`: public record URLs and attachment names. Internal IDs, signed download URLs, attachment hashes, and original submissions are excluded.

Respondent attribution reflects the published source labels. Anonymous respondents remain labelled Anonymous. Refer to the methodology and limitations in `../README.md` and `../REPORT.md`.
