"""Build the NHMRC Investigator Grant career-stage panel, 2019-2025.

Inputs (see fetch_sources.sh and source-notes.md):
  - AAMRI 2023 and 2024 reports: national columns of Table 2 (2019-2021,
    2023, 2024) and Table 3 (funding by level, 2023 and 2024).
  - NHMRC 2022 Investigator Grants outcomes factsheet, Table 2 (2019-2022).
    Supplies the 2022 round and independently re-checks 2019-2021.
  - nhmrc_2025_snapshot_transcribed.csv: the 2025 round, transcribed from the
    bar chart in NHMRC's 2025 outcomes snapshot (no table is published).
    Checked against the snapshot's printed totals and per-level shares.

Every overlapping round must agree across sources or the script stops. Writes:

  investigator_outcomes.csv   one row per round x level (applications, funded,
                              funded rate, funding awarded where published)
  career_stage_summary.csv    early-career vs senior comparison, by round and pooled

Usage:
  bash fetch_sources.sh sources
  python3 -I build_investigator_outcomes.py sources .

Needs Python 3.9+ and poppler's `pdftotext` on PATH. No Python packages.
"""
import csv
import re
import subprocess
import sys
from pathlib import Path

REPORTS = {
    "AAMRI-2023-NHMRC-outcomes.pdf": "AAMRI (2024), 2023 NHMRC grant outcomes, Tables 2-3",
    "AAMRI-2024-NHMRC-outcomes.pdf": "AAMRI (2025), 2024 NHMRC grant outcomes, Tables 2-3",
}
LEVELS = {
    "Leadership Level 3": "L3",
    "Leadership Level 2": "L2",
    "Leadership Level 1": "L1",
    "Emerging Leadership Level 2": "EL2",
    "Emerging Leadership Level 1": "EL1",
}
FUNDING_LABELS = {
    "Leadership Level 3": "L3",
    "Leadership Level 2": "L2",
    "Leadership Level 1": "L1",
    "Emerging Leadership 2": "EL2",
    "Emerging Leadership 1": "EL1",
}
FACTSHEET_2022 = "NHMRC-2022-Investigator-Grants-factsheet.pdf"
SNAPSHOT_2025 = Path(__file__).resolve().parent / "nhmrc_2025_snapshot_transcribed.csv"
WORKBOOKS = Path(__file__).resolve().parent / "workbook_outcomes.csv"
# Printed on the 2025 snapshot: totals, and share of grants awarded by level.
SNAPSHOT_2025_TOTALS = (1715, 229)
SNAPSHOT_2025_SHARES = {"EL1": 33.2, "EL2": 19.2, "L1": 13.5, "L2": 14.0, "L3": 20.1}
ORDER = ["EL1", "EL2", "L1", "L2", "L3"]
STAGE = {"EL1": "early career", "EL2": "early career", "L1": "mid career",
         "L2": "senior", "L3": "most senior"}


def text_of(pdf: Path) -> list[str]:
    out = subprocess.run(["pdftotext", "-layout", str(pdf), "-"],
                         check=True, capture_output=True, text=True).stdout
    return out.splitlines()


def parse_table2(lines):
    """Yield (round, level, apps, funded, rate) from the national columns of Table 2."""
    start = next(i for i, l in enumerate(lines) if l.strip().startswith("Table 2."))
    year = None
    for line in lines[start + 1:]:
        s = line.strip()
        if s.startswith("Table 3."):
            break
        m = re.match(r"(\d{4}) Investigator Grants$", s)
        if m:
            year = int(m.group(1))
            continue
        for label, code in LEVELS.items():
            if s.startswith(label + " "):
                nums = s[len(label):].split()
                # First three columns are the national scheme totals.
                apps, funded, rate = int(nums[0]), int(nums[1]), float(nums[2].rstrip("%"))
                yield year, code, apps, funded, rate


def parse_table3(lines):
    """Yield (level, amount_aud) from the national column of Table 3."""
    start = next(i for i, l in enumerate(lines) if l.strip().startswith("Table 3."))
    m = re.search(r"in (\d{4})", lines[start])
    year = int(m.group(1))
    for line in lines[start + 1:start + 40]:
        s = line.strip()
        for label, code in FUNDING_LABELS.items():
            if s.startswith(label + " "):
                amt = re.search(r"\$([\d,]+)", s)
                yield year, code, int(amt.group(1).replace(",", ""))


def parse_factsheet_2022(lines):
    """Yield (round, level, apps, funded, rate) from Table 2 of the 2022 factsheet.

    Rows are printed level by level (L3, L2, L1, EL2, EL1), four rounds each,
    with the level label on a separate line, so rows are assigned by order.
    """
    start = next(i for i, l in enumerate(lines) if "Statistics by leadership level" in l)
    pat = re.compile(r"^\s*(?:[A-Za-z ()0-9]*?\s)?(20(?:19|20|21|22))\s+(\d+)\s+(\d+)\s+([\d.]+)%")
    found = []
    for line in lines[start + 1:]:
        if line.startswith("Page "):
            break
        m = pat.match(line)
        if m:
            found.append(tuple(m.groups()))
    levels = ["L3", "L2", "L1", "EL2", "EL1"]
    if len(found) != 20:
        sys.exit(f"Expected 20 rows in 2022 factsheet Table 2, found {len(found)}")
    for i, (yr, apps, funded, rate) in enumerate(found):
        yield int(yr), levels[i // 4], int(apps), int(funded), float(rate)


def snapshot_2025():
    """Aggregate the transcribed 2025 chart by level and check it against printed figures."""
    agg = {}
    for r in csv.DictReader(open(SNAPSHOT_2025)):
        a, f = agg.get(r["level"], (0, 0))
        agg[r["level"]] = (a + int(r["applications"]), f + int(r["funded"]))
    tot = tuple(sum(v[i] for v in agg.values()) for i in (0, 1))
    if tot != SNAPSHOT_2025_TOTALS:
        sys.exit(f"2025 transcription totals {tot} != printed {SNAPSHOT_2025_TOTALS}")
    for lvl, share in SNAPSHOT_2025_SHARES.items():
        if abs(agg[lvl][1] / tot[1] * 100 - share) > 0.06:
            sys.exit(f"2025 {lvl} share of grants does not match printed {share}%")
    for lvl, (a, f) in agg.items():
        yield 2025, lvl, a, f


def add(rows, year, code, apps, funded, source, rate=None):
    key = (year, code)
    if rate is not None and abs(funded / apps * 100 - rate) > 0.06:
        sys.exit(f"Printed rate {rate} != {funded}/{apps} for {key}")
    if key in rows:
        prev = rows[key]
        if (prev["applications"], prev["funded"]) != (apps, funded):
            sys.exit(f"Sources disagree for {key}: {prev} vs {(apps, funded)}")
        prev["source"] += "; " + source
        return
    rows[key] = dict(round=year, level=code, career_stage=STAGE[code],
                     applications=apps, funded=funded,
                     funded_rate_percent=round(funded / apps * 100, 1), source=source)


def main(src: Path, out: Path):
    rows, amounts = {}, {}
    for fname, source in REPORTS.items():
        lines = text_of(src / fname)
        for year, code, apps, funded, rate in parse_table2(lines):
            add(rows, year, code, apps, funded, source, rate)
        for year, code, amt in parse_table3(lines):
            amounts[(year, code)] = amt
    for year, code, apps, funded, rate in parse_factsheet_2022(text_of(src / FACTSHEET_2022)):
        add(rows, year, code, apps, funded, "NHMRC (2022), Investigator Grants 2022 Outcomes Factsheet, Table 2", rate)
    for year, code, apps, funded in snapshot_2025():
        add(rows, year, code, apps, funded,
            "NHMRC (2025), 2025 Investigator Grants Outcomes snapshot (chart, transcribed)")

    # Cross-check against NHMRC's own workbooks and take funding amounts from them.
    wb = {(int(r["round"]), r["level"]): r for r in csv.DictReader(open(WORKBOOKS))}
    for (year, code), w in wb.items():
        apps, funded, amt = int(w["applications"]), int(w["funded"]), int(w["funding_awarded_aud"])
        if code == "L1-L3":  # 2019: NHMRC's workbook reports Leadership levels combined only
            parts = [rows[(year, l)] for l in ("L1", "L2", "L3")]
            if (sum(p["applications"] for p in parts), sum(p["funded"] for p in parts)) != (apps, funded):
                sys.exit(f"{year} L1-L3 sum disagrees with NHMRC workbook")
            for p in parts:
                p["source"] += "; NHMRC Summary of results workbook (L1-L3 combined total only)"
            continue
        add(rows, year, code, apps, funded, "NHMRC Summary of results workbook")
        if (year, code) in amounts and abs(amounts[(year, code)] - amt) > 1:
            sys.exit(f"Funding for {(year, code)} disagrees: AAMRI {amounts[(year, code)]} vs workbook {amt}")
        amounts[(year, code)] = amt
    missing = [k for k in rows if k[0] != 2019 and k not in wb]
    if missing:
        sys.exit(f"Rounds/levels missing from NHMRC workbooks: {missing}")

    out.mkdir(parents=True, exist_ok=True)
    fields = ["round", "level", "career_stage", "applications", "funded",
              "funded_rate_percent", "funding_awarded_aud", "source"]
    with open(out / "investigator_outcomes.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for key in sorted(rows, key=lambda k: (k[0], ORDER.index(k[1]))):
            r = rows[key]
            r["funding_awarded_aud"] = amounts.get(key, "")
            w.writerow(r)

    # Senior vs early-career comparison.
    def pool(years, levels):
        a = sum(rows[(y, l)]["applications"] for y in years for l in levels)
        f = sum(rows[(y, l)]["funded"] for y in years for l in levels)
        return a, f, f / a * 100

    years = sorted({k[0] for k in rows})
    groups = {"early_career_EL1_EL2": ["EL1", "EL2"], "mid_career_L1": ["L1"],
              "senior_L2": ["L2"], "most_senior_L3": ["L3"]}
    with open(out / "career_stage_summary.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["period", "group", "applications", "funded", "funded_rate_percent",
                    "ratio_to_early_career"])
        for period, ys in [(str(y), [y]) for y in years] + [
                (f"pooled {years[0]}-{years[-1]} ({len(years)} rounds)", years)]:
            base = pool(ys, groups["early_career_EL1_EL2"])[2]
            for g, levels in groups.items():
                a, fu, rate = pool(ys, levels)
                w.writerow([period, g, a, fu, round(rate, 1), round(rate / base, 2)])
    print(f"Wrote {len(rows)} round-level rows for rounds {years}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(Path(sys.argv[1]), Path(sys.argv[2]))
