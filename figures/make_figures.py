"""Draft figures for the essay's "my own analysis" claims.

Run from the repository root:
    python3 -I figures/make_figures.py

Reads only CSVs in this repository and writes, into figures/:
    fig1_nhmrc_success_by_level.{png,svg}   + data/fig1_nhmrc_success_by_level.csv
    fig2_inventors_abroad.{png,svg}         + data/fig2_inventors_abroad.csv

The chart-ready CSVs in figures/data/ are what an editor needs to restyle the
figures in another tool. Needs matplotlib (tested with 3.11).
"""
import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
FIG = ROOT / "figures"
OUT = FIG / "data"
OUT.mkdir(parents=True, exist_ok=True)

# Okabe-Ito colour-blind-safe palette.
COL = {"EL1": "#56B4E9", "EL2": "#0072B2", "L1": "#999999", "L2": "#E69F00",
       "L3": "#D55E00", "all": "#0072B2", "us": "#D55E00"}
LABEL = {"EL1": "Emerging Leadership 1", "EL2": "Emerging Leadership 2",
         "L1": "Leadership 1", "L2": "Leadership 2", "L3": "Leadership 3 (most senior)"}

plt.rcParams.update({"font.size": 10, "axes.spines.top": False,
                     "axes.spines.right": False, "svg.fonttype": "none"})


def read(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def save(fig, name):
    for ext in ("png", "svg"):
        fig.savefig(FIG / f"{name}.{ext}", dpi=300, bbox_inches="tight")
    plt.close(fig)


def fig1():
    rows = read(ROOT / "data/nhmrc/investigator_outcomes.csv")
    summ = read(ROOT / "data/nhmrc/career_stage_summary.csv")
    rounds = sorted({int(r["round"]) for r in rows})
    early = {int(s["period"]): float(s["funded_rate_percent"]) for s in summ
             if s["group"] == "early_career_EL1_EL2" and s["period"].isdigit()}
    ratio = {int(s["period"]): float(s["ratio_to_early_career"]) for s in summ
             if s["group"] == "most_senior_L3" and s["period"].isdigit()}

    with open(OUT / "fig1_nhmrc_success_by_level.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["round", "EL1", "EL2", "L1", "L2", "L3",
                    "early_career_EL1_EL2_pooled", "L3_to_early_career_ratio"])
        for y in rounds:
            by = {r["level"]: float(r["funded_rate_percent"]) for r in rows
                  if int(r["round"]) == y}
            w.writerow([y] + [by[l] for l in ("EL1", "EL2", "L1", "L2", "L3")]
                       + [early[y], ratio[y]])

    fig, ax = plt.subplots(figsize=(7, 4.2))
    for lvl in ("L3", "L2", "EL1", "EL2", "L1"):
        by = {int(r["round"]): float(r["funded_rate_percent"]) for r in rows
              if r["level"] == lvl}
        xs = list(range(rounds[0], rounds[-1] + 1))
        ys = [by.get(y, float("nan")) for y in xs]  # NaN breaks the line at missing rounds
        ax.plot(xs, ys, marker="o", lw=2.2 if lvl == "L3" else 1.4,
                color=COL[lvl], label=LABEL[lvl])
    ax.axvspan(2021.6, 2022.4, color="#eeeeee", zorder=0)
    ax.text(2022, 2, "2022\nnot yet\nin dataset", ha="center", fontsize=8, color="#666666")
    ax.set_xticks(range(rounds[0], rounds[-1] + 1))
    ax.set_ylim(0, 55)
    ax.set_ylabel("Applications funded (%)")
    ax.set_title("NHMRC Investigator Grants: the most senior level is funded\n"
                 "at about 2–4× the early-career rate", loc="left", fontsize=11)
    ax.legend(frameon=False, fontsize=8, loc="upper right")
    fig.text(0, -0.04, "Source: NHMRC national outcomes as tabulated in AAMRI 2023 and 2024 "
             "outcome analyses (Table 2). Analysis: J. Dalton.", fontsize=7, color="#555555")
    save(fig, "fig1_nhmrc_success_by_level")


def fig2():
    rows = {r["window"]: r for r in
            read(ROOT / "data/inventor-mobility/out/windows.csv")}
    decades = ["1981-1990", "1991-2000", "2001-2010", "2011-2020"]
    with open(OUT / "fig2_inventors_abroad.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["window", "pct_au_origin_inventors_patenting_abroad",
                    "pct_of_those_in_US", "au_origin_inventors_abroad",
                    "au_origin_inventors_in_au", "note"])
        for win in decades + ["2016-2020"]:
            r = rows[win]
            w.writerow([win, r["em_rate"], r["diaspora_US_share"], r["diaspora"],
                        r["residents"],
                        "half-decade; not comparable with decade windows" if win == "2016-2020" else ""])

    fig, ax = plt.subplots(figsize=(7, 4.2))
    x = range(len(decades))
    vals = [float(rows[d]["em_rate"]) for d in decades]
    us = [float(rows[d]["em_rate"]) * float(rows[d]["diaspora_US_share"]) / 100 for d in decades]
    ax.bar(x, vals, color=COL["all"], width=0.6, label="Patenting abroad (all countries)")
    ax.bar(x, us, color=COL["us"], width=0.6, label="…of which in the US")
    for i, v in enumerate(vals):
        ax.text(i, v + 0.3, f"{v:.1f}%", ha="center", fontsize=9)
    ax.set_xticks(list(x), [d.replace("-", "–") for d in decades])
    ax.set_ylim(0, 16)
    ax.set_ylabel("Share of Australian-origin inventors (%)")
    ax.set_title("The share of Australian inventors patenting abroad has doubled\n"
                 "since the 1980s; about 60% of them are in the US", loc="left", fontsize=11)
    ax.legend(frameon=False, fontsize=8, loc="upper left")
    fig.text(0, -0.04, "Source: USPTO granted patents via PatentsView (May 2025 release), by filing "
             "date. Analysis: J. Dalton (unpublished).", fontsize=7, color="#555555")
    save(fig, "fig2_inventors_abroad")


if __name__ == "__main__":
    fig1()
    fig2()
    print("Wrote figures to", FIG)
