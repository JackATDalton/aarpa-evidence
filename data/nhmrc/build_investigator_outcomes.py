"""Build the NHMRC Investigator Grant career-stage panel from the AAMRI reports.

Reads the national ("Total for Investigator Grant Scheme") columns of Table 2
and the national funding column of Table 3 in each AAMRI report, cross-checks
rounds that appear in both reports, and writes:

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


def main(src: Path, out: Path):
    rows, amounts = {}, {}
    for fname, source in REPORTS.items():
        lines = text_of(src / fname)
        for year, code, apps, funded, rate in parse_table2(lines):
            key = (year, code)
            if key in rows:
                prev = rows[key]
                if (prev["applications"], prev["funded"]) != (apps, funded):
                    sys.exit(f"Reports disagree for {key}: {prev} vs {(apps, funded)}")
                prev["source"] += "; " + source
                continue
            if abs(funded / apps * 100 - rate) > 0.06:
                sys.exit(f"Printed rate {rate} != {funded}/{apps} for {key}")
            rows[key] = dict(round=year, level=code, career_stage=STAGE[code],
                             applications=apps, funded=funded,
                             funded_rate_percent=round(funded / apps * 100, 1),
                             source=source)
        for year, code, amt in parse_table3(lines):
            amounts[(year, code)] = amt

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
