"""Extract NHMRC Investigator Grant outcomes by level (and funded-CIA average age) from NHMRC's own
"Summary of results" workbooks, one per round, 2019-2025. The workbooks are committed in raw/
(original URLs, Internet Archive captures and SHA-256 in workbook_sources.csv).

Usage (from data/nhmrc/):  python3 -I extract_workbooks.py
Requires: openpyxl (pip install openpyxl).
Outputs:
  workbook_outcomes.csv    round x level: applications, funded, funded rate, funding awarded (all rounds).
                           build_investigator_outcomes.py cross-checks its panel against this file and
                           takes funding_awarded_aud from it.
  investigator_totals.csv  scheme totals per round
  cia_average_age.csv      mean age of funded CIAs by level and gender (published for 2019-2021 only)
"""
import csv, hashlib, os, re
import openpyxl

HERE = os.path.dirname(os.path.abspath(__file__))
LEVELS = {"leadership level 3": "L3", "leadership level 2": "L2", "leadership level 1": "L1",
          "emerging leadership level 2": "EL2", "emerging leadership level 1": "EL1",
          "leadership levels": "L1-L3", "leadership": "L1-L3"}
ORDER = ["EL1", "EL2", "L1", "L2", "L3", "L1-L3"]


def cells(row):
    return [c for c in row if c is not None and str(c).strip() != ""]


def level_of(label):
    return LEVELS.get(re.sub(r"\s+", " ", str(label)).strip().lower())


sources = list(csv.DictReader(open(os.path.join(HERE, "workbook_sources.csv"))))
outcomes, totals, ages = [], [], []
for s in sources:
    path = os.path.join(HERE, s["local_file"])
    assert hashlib.sha256(open(path, "rb").read()).hexdigest() == s["sha256"], f"checksum mismatch: {path}"
    rnd = int(s["round"])
    src = f"NHMRC Summary of results workbook, {rnd} round, sheet '{{}}'"
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)

    # --- Investigator Grants sheet: scheme total + by-level table
    ws = next(w for w in wb.worksheets if w.title.strip().lower().startswith("investigator"))
    rows = [cells(r) for r in ws.iter_rows(values_only=True)]
    rows = [r for r in rows if r]
    # scheme total: first row whose label starts with "<year> Investigator Grants" or "Investigator Grants"
    tot = next(r for r in rows if re.match(r"^(\d{4} )?Investigator Grants\d?$", str(r[0]).strip()) and len(r) >= 5)
    totals.append(dict(round=rnd, applications=tot[1], funded=tot[2],
                       funded_rate_percent=round(100 * tot[2] / tot[1], 1), funding_awarded_aud=round(tot[4]),
                       source=src.format(ws.title.strip())))
    i = next(k for k, r in enumerate(rows) if "by leadership level" in str(r[0]).lower())
    n_lv = 0
    for r in rows[i + 2:]:
        if str(r[0]).strip().lower() == "total":
            assert r[1] == tot[1] and r[2] == tot[2], f"{rnd}: level rows do not sum to scheme total"
            break
        lv = level_of(r[0])
        assert lv, f"{rnd}: unexpected level label {r[0]!r}"
        outcomes.append(dict(round=rnd, level=lv, applications=r[1], funded=r[2],
                             funded_rate_percent=round(100 * r[2] / r[1], 1), funding_awarded_aud=round(r[4]),
                             source=src.format(ws.title.strip())))
        n_lv += 1
    assert n_lv in (3, 5), f"{rnd}: found {n_lv} level rows"

    # --- average age of funded CIAs (Gender and Age sheet; 2019-2021 rounds only)
    ga = [w for w in wb.worksheets if "age" in w.title.lower() and "gender" in w.title.lower()]
    for w in ga:
        rows = [cells(r) for r in w.iter_rows(values_only=True)]
        rows = [r for r in rows if r]
        try:
            i = next(k for k, r in enumerate(rows) if "average age" in str(r[0]).lower())
        except StopIteration:
            continue
        hdr = [str(h).strip() for h in rows[i + 1]]
        col = {h: k for k, h in enumerate(hdr)}  # header excludes the label column
        in_inv = False
        for r in rows[i + 2:]:
            lab = str(r[0]).strip()
            if lab.lower().startswith("investigator grants") and len(r) == 1:
                in_inv = True
                continue
            if lab.lower().startswith("investigator grants total"):
                lv = "All levels"
            elif in_inv and level_of(lab):
                lv = level_of(lab)
            else:
                if in_inv:
                    break
                continue
            vals = r[1:]
            def get(name):
                k = col.get(name)
                if k is None or k - 1 >= len(vals):
                    return ""
                v = vals[k - 1]
                return round(float(v), 1) if isinstance(v, (int, float)) else ""
            ages.append(dict(round=rnd, level=lv, female_cia=get("Female CIA"), male_cia=get("Male CIA"),
                             all_cia=get("All CIA"), source=src.format(w.title.strip())))
            if lv == "All levels":
                break

outcomes.sort(key=lambda d: (d["round"], ORDER.index(d["level"])))


def write(name, rows):
    with open(os.path.join(HERE, name), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"{name}: {len(rows)} rows")


write("workbook_outcomes.csv", outcomes)
write("investigator_totals.csv", sorted(totals, key=lambda d: d["round"]))
write("cia_average_age.csv", ages)
