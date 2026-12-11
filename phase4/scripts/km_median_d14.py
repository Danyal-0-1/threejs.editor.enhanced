#!/usr/bin/env python3
"""km_median_d14.py: the Kaplan-Meier medians of a finished run, corrected (deviation D14).

    run/.venv/bin/python phase4/scripts/km_median_d14.py --run-dir phase3_3/sol_results/heldout-20261007a
    run/.venv/bin/python phase4/scripts/km_median_d14.py --run-dir phase4/results/dev-20261023a

THE FAULT. The median is the first event at which the survival curve S <= 1/2. Before D14 it was
computed in floating point, and a curve that reaches exactly 1/2 at an event could come out as
0.5000000000000001, moving the median to the next event. D14 computes S in exact fractions
(p4/analysis/kstar.py, kaplan_meier); this script applies that to runs exported before D14.

WHAT IT DOES, for every km_summary row of the run's csv/kstar_survival.csv (model x grammar x
population):
  1. rebuilds the site rows the export used, from the same CSV;
  2. REPRODUCES the exported median and its bootstrap interval with the pre-D14 arithmetic, with
     the run's own bootstrap settings (B, seed, cluster unit, minimum clusters), and refuses on any
     difference, so the correction starts from exactly the registered numbers;
  3. computes the median and the interval again in exact arithmetic.
Nothing else changes: rates, effects, reach, censoring and the curves are untouched.

Output, in <run>/analysis_addenda/km_median_d14/:
  km_medians_d14.csv   every group: exported and corrected median and interval, and what moved
  README.md            the summary, with every median that moved
Nothing in csv/, plots/ or reports/ is written. CPU only; about two minutes per run.
"""

from __future__ import annotations

import argparse
import csv
import datetime
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(REPO, "phase4", "code"))

import p4  # noqa: E402,F401
from p4.analysis import analysis as AN  # noqa: E402
from p4.analysis import kstar  # noqa: E402


def die(msg: str):
    raise SystemExit(f"REFUSED: {msg}")


def fnum(x):
    try:
        v = float(x)
        return v if math.isfinite(v) else None
    except (TypeError, ValueError):
        return None


def site_rows(path: str) -> tuple[list[dict], list[dict]]:
    sites, summ = [], []
    with open(path, encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if r["record_type"] == "site" and r["status"] == "ok":
                sites.append({"model": r["model"], "family": r["family"], "template": r["template"],
                              "site_id": r["site_id"],
                              "k_star": fnum(r["k_star"]),
                              "already_correct": r["already_correct"] == "True",
                              "censored": r["censored"] == "True",
                              "top_rung": fnum(r["top_rung"])})
            elif r["record_type"] == "km_summary":
                summ.append(r)
    return sites, summ


def times_events(rows: list[dict], wrong_only: bool):
    use = [r for r in rows if not (wrong_only and r["already_correct"])]
    return ([r["top_rung"] if r["censored"] else r["k_star"] for r in use],
            [not r["censored"] for r in use])


def stat_pre(wrong_only: bool):
    def f(rows):
        m = kstar.kaplan_meier_median_pre_d14(*times_events(rows, wrong_only))
        if m is None:
            raise ValueError("median not reached")
        return m
    return f


def stat_d14(wrong_only: bool):
    def f(rows):
        m = kstar.kaplan_meier(*times_events(rows, wrong_only), population="x").median
        if m is None:
            raise ValueError("median not reached")
        return m
    return f


def interval(rows, stat, cfg):
    iv = AN.cluster_bootstrap(rows, stat, unit=cfg["unit"], B=cfg["B"], seed=cfg["seed"],
                              min_clusters=cfg["min_clusters"])
    return (None, None) if iv is None else (iv.lo, iv.hi)


def same(a, b) -> bool:
    if a is None or b is None:
        return a is None and b is None
    return abs(a - b) < 1e-9


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--run-dir", required=True)
    a = ap.parse_args(argv)
    rd = os.path.abspath(a.run_dir)
    rc = json.load(open(os.path.join(rd, "manifests", "run_config.json")))
    c = rc.get("config", rc)
    cfg = {"B": int(c["analysis"]["B"]), "seed": int(c["seeds"]["bootstrap"]),
           "unit": c["analysis"]["unit"], "min_clusters": int(c["analysis"]["min_clusters"])}
    sites, summ = site_rows(os.path.join(rd, "csv", "kstar_survival.csv"))
    if not summ:
        die("no km_summary rows: has the run been exported?")

    out, moved = [], []
    for s in summ:
        wrong_only = s["population"] == "INITIALLY_WRONG"
        g = [r for r in sites if r["model"] == s["model"] and r["family"] == s["family"]]
        rows = [r for r in g if not r["already_correct"]] if wrong_only else g
        exp_med = fnum(s["km_median"])            # "NOT REACHED" -> None
        exp_lo, exp_hi = fnum(s["ci_lo"]), fnum(s["ci_hi"])
        # 1-2: the exported numbers, reproduced with the pre-D14 arithmetic
        pre = kstar.kaplan_meier_median_pre_d14(*times_events(g, wrong_only))
        if not same(pre, exp_med):
            die(f"{s['model']} {s['family']} {s['population']}: pre-D14 median {pre} != exported {s['km_median']}")
        lo0, hi0 = interval(rows, stat_pre(wrong_only), cfg)
        if not (same(lo0, exp_lo) and same(hi0, exp_hi)):
            die(f"{s['model']} {s['family']} {s['population']}: pre-D14 interval [{lo0}, {hi0}] != "
                f"exported [{s['ci_lo']}, {s['ci_hi']}]")
        # 3: corrected
        km = kstar.kaplan_meier(*times_events(g, wrong_only), population=s["population"])
        if (km.n, km.n_events, km.n_censored) != (int(s["n"]), int(s["n_events"]), int(s["n_censored"])):
            die(f"{s['model']} {s['family']}: counts differ from the export")
        lo1, hi1 = interval(rows, stat_d14(wrong_only), cfg)
        row = {"model": s["model"], "family": s["family"], "population": s["population"],
               "n": km.n, "n_events": km.n_events, "n_censored": km.n_censored,
               "km_median_exported": s["km_median"],
               "km_median_d14": km.median if km.median is not None else "NOT REACHED",
               "ci_lo_exported": s["ci_lo"], "ci_hi_exported": s["ci_hi"],
               "ci_lo_d14": "" if lo1 is None else lo1, "ci_hi_d14": "" if hi1 is None else hi1,
               "median_moved": not same(km.median, exp_med),
               "interval_moved": not (same(lo1, exp_lo) and same(hi1, exp_hi))}
        out.append(row)
        if row["median_moved"] or row["interval_moved"]:
            moved.append(row)
        print(f"{s['model'][-34:]:34s} {s['family']} {s['population'][:9]:9s} "
              f"median {s['km_median']:>10s} -> {row['km_median_d14']!s:>10s}"
              f"{'   MOVED' if row['median_moved'] else ''}")

    od = os.path.join(rd, "analysis_addenda", "km_median_d14")
    os.makedirs(od, exist_ok=True)
    with open(os.path.join(od, "km_medians_d14.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(out[0]))
        w.writeheader()
        w.writerows(out)

    def f2(x):
        v = fnum(x)
        return "not reached" if v is None else f"{v:.2f}"

    wr = [r for r in out if r["population"] == "INITIALLY_WRONG"]
    mv = [r for r in wr if r["median_moved"]]
    lines = [
        f"# Kaplan-Meier medians, corrected (deviation D14): `{os.path.basename(rd)}`", "",
        f"Made by `phase4/scripts/km_median_d14.py` on {datetime.date.today().isoformat()}.", "",
        "**The fault.** The median is the first event at which the survival curve S <= 1/2; computed "
        "in floating point, a curve that reaches exactly 1/2 could come out as 0.5000000000000001 and "
        "move the median to the next event. D14 computes S in exact fractions.", "",
        "**How this was made.** For every group the script first reproduced the exported median and "
        f"its interval with the old arithmetic and the run's own bootstrap (B = {cfg['B']}, seed "
        f"{cfg['seed']}, clusters = {cfg['unit']}): all {len(out)} medians and intervals reproduced "
        "exactly. Then it computed both again in exact arithmetic.", "",
        f"**Result.** {len(out)} groups (model x grammar x population). The registered endpoint is the "
        f"INITIALLY_WRONG population: there, **{len(mv)} of {len(wr)} medians moved**; "
        f"{sum(r['interval_moved'] for r in wr)} intervals moved. Every other number of the run is unchanged.", "",
        "| model | grammar | exported median | D14 median | exported 95% interval | D14 95% interval |",
        "|---|---|---:|---:|---|---|"]
    for r in sorted(wr, key=lambda r: (r["model"], r["family"])):
        if r["median_moved"] or r["interval_moved"]:
            lines.append(f"| {r['model']} | {r['family']} | {f2(r['km_median_exported'])} | "
                         f"**{f2(r['km_median_d14'])}** | [{f2(r['ci_lo_exported'])}, {f2(r['ci_hi_exported'])}] | "
                         f"[{f2(r['ci_lo_d14'])}, {f2(r['ci_hi_d14'])}] |")
    lines += ["", "Every group, both populations: `km_medians_d14.csv`."]
    open(os.path.join(od, "README.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print(f"\n{len(mv)} of {len(wr)} INITIALLY_WRONG medians moved -> {od}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
