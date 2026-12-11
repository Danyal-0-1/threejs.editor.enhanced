#!/usr/bin/env python3
"""h5_corrected_test_d15.py: H5's registered test with each model's own targeted repair (deviation D15).

    run/.venv/bin/python phase4/scripts/h5_corrected_test_d15.py --fix-run phase4/results/<the D15 run>
    run/.venv/bin/python phase4/scripts/h5_corrected_test_d15.py --simulate      (checks the machinery only)

INPUT
  * Phase 3.3's held-out run (phase3_3/sol_results/heldout-20261007a): csv/arm_a_long.csv (the
    reversions before repair), merged/h5.jsonl (every arm as registered), manifests/h5_arms.json,
    and D13's result (analysis_addenda/phase4_fixes/F2_h5_registered_test.csv);
  * the D15 re-run (--fix-run): its merged/h5.jsonl, the targeted arm scored again with each
    model's own repair (phase4/code/sol/h5fix_d15.sh).

CHECKS, before any corrected number is computed (it refuses on any failure):
  1. D13's registered test is reproduced exactly from Phase 3.3's rows, with the same bootstrap draws;
  2. the re-run covers exactly the registered targeted cells and sites, with the registered roles;
  3. in the 16 cells where the registered run scored the intended repair, the re-scored margins equal
     the registered ones (|difference| < 1e-3 nats and the same sign at every site): D15 item 3.

THEN the registered test (targeted - random per changed symbol, 95% template-cluster interval,
control degradation <= the registered tolerance; each family separately) and D13's repaired/control
split, with the re-scored targeted rows in place of the registered ones. The random and global rows
are the registered ones.

--simulate uses the registered targeted rows as if they were the re-run's: every check must pass and
the "corrected" result must equal D13's, which shows the machinery changes nothing by itself.

Output: <Phase 3.3 run>/analysis_addenda/h5_d15/ (with --simulate: a temporary folder).
"""

from __future__ import annotations

import argparse
import datetime
import importlib.util
import json
import os
import tempfile
from collections import defaultdict

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
P33_RUN = os.path.join(REPO, "phase3_3", "sol_results", "heldout-20261007a")
GRAMMARS = ("dom", "blk")
SCORED_BY_ALL = ("dom", "meta-llama/Llama-3.2-1B-Instruct")   # whose targeted repair every cell got
TOL_NATS = 1e-3


def _load(name: str, path: str):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# D13's helpers and bootstrap draws, used as they are (not copied)
FH = _load("fix_heldout_problems", os.path.join(HERE, "fix_heldout_problems.py"))
PF = FH.PF
die, read_csv, short, fmt_ci, write_csv, md_table = (FH.die, FH.read_csv, FH.short, FH.fmt_ci,
                                                     FH.write_csv, FH.md_table)


def jsonl(path: str):
    if not os.path.exists(path):
        die(f"{path} is missing (Phase 3.3: bash phase3_3/sol_results/restore_large_files.sh heldout-20261007a)")
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            if line.strip():
                yield json.loads(line)


def accumulate(rows, before) -> dict:
    """Per (model, family, lexicon, arm, seed): per-template counts, exactly as D13's F2 counts them."""
    acc: dict[tuple, dict] = {}
    for r in rows:
        if r.get("status") != "ok" or (r["model"], r["orig_site_id"]) not in before:
            continue
        key = (r["model"], r["family"], r["lexicon"], r["arm"], int(r["seed"]))
        d = acc.setdefault(key, {"n_changed": r["n_changed"] or 1, "t": defaultdict(lambda: np.zeros(7))})
        v = d["t"][r["template"]]
        part = 0 if r["repaired_role"] else 3
        v[part] += 1
        v[part + 1] += before[(r["model"], r["orig_site_id"])]
        v[part + 2] += bool(r["reverted_after"])
        if r["repaired_role"]:
            v[6] += bool(r["silent_error_after"])
    return acc


def registered_test(acc: dict, tpl: dict, tolerance: float):
    """D13's F2 and F4, family by family: the registered test and the repaired/control split."""
    tix = {g: {t: i for i, t in enumerate(tpl[g])} for g in GRAMMARS}

    def vec(key, j):
        x = np.zeros(len(tpl[key[1]]))
        for t, v in acc[key]["t"].items():
            x[tix[key[1]][t]] = v[j]
        return x

    def arm_stats(key, W):
        return FH.h5_parts([vec(key, j) for j in range(6)], acc[key]["n_changed"], W)

    seeds = sorted({k[4] for k in acc if k[3] == "random"})
    stats = ("D", "Drep", "Dctl", "CD")
    fam, by_model, by_cell = {}, [], []
    model_p, model_rows = {}, {}
    for g in GRAMMARS:
        W = PF.draws(tpl[g], f"{g}/phase4/h5_registered")
        ones = np.ones((1, len(tpl[g])))
        cells = sorted({(k[0], k[2]) for k in acc if k[1] == g})
        reps = {s: [] for s in stats}
        points = {s: [] for s in stats}
        pm_reps, pm_pts = defaultdict(list), defaultdict(list)
        for (m, lx) in cells:
            res = {}
            for WW, tag in ((ones, "pt"), (W, "bs")):
                t_ = arm_stats((m, g, lx, "targeted", 0), WW)
                rnd = [arm_stats((m, g, lx, "random", s), WW) for s in seeds]
                res[tag] = {"D": t_["all"] - np.mean([x["all"] for x in rnd], axis=0),
                            "Drep": t_["rep"] - np.mean([x["rep"] for x in rnd], axis=0),
                            "Dctl": t_["ctl"] - np.mean([x["ctl"] for x in rnd], axis=0),
                            "CD": t_["cdeg"]}
            for s in stats:
                reps[s].append(res["bs"][s])
                points[s].append(float(res["pt"][s][0]))
            pm_reps[m].append(res["bs"]["D"])
            pm_pts[m].append(float(res["pt"]["D"][0]))
            iv = PF.interval(res["bs"]["D"])
            by_cell.append({"model": short(m), "grammar": g, "lexicon": lx,
                            "targeted − random per symbol [95% CI]": fmt_ci(float(res["pt"]["D"][0]), iv, 2),
                            "_D": float(res["pt"]["D"][0])})
        point = {s: float(np.mean(points[s])) for s in stats}
        iv = {s: PF.interval(np.mean(np.vstack(reps[s]), axis=0)) for s in stats}
        fam[g] = {"cells": len(cells), "D": point["D"], "D_iv": iv["D"], "CD": point["CD"], "CD_iv": iv["CD"],
                  "Drep": point["Drep"], "Drep_iv": iv["Drep"], "Dctl": point["Dctl"], "Dctl_iv": iv["Dctl"],
                  "supported": bool(iv["D"][0] > 0 and point["CD"] <= tolerance),
                  "cells_targeted_beats_random": sum(1 for p in points["D"] if p > 0)}
        for m in sorted(pm_reps):
            mrep = np.mean(np.vstack(pm_reps[m]), axis=0)
            model_p[(m, g)] = FH.two_sided_p(mrep)
            model_rows[(m, g)] = {"model": short(m), "grammar": g,
                                  "targeted − random per symbol [95% CI]":
                                      fmt_ci(float(np.mean(pm_pts[m])), PF.interval(mrep), 2)}
    adj = FH.holm(model_p)
    for k, row in model_rows.items():
        row["two-sided p"] = f"{model_p[k]:.3f}" if model_p[k] > 0 else f"< {1 / FH.B:.4f}"
        row["Holm p (20 tests)"] = f"{adj[k]:.3f}" if adj[k] > 0 else f"< {20 / FH.B:.3f}"
        by_model.append(row)
    return fam, by_model, by_cell


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--fix-run", help="the D15 re-run's results folder (with merged/h5.jsonl)")
    ap.add_argument("--simulate", action="store_true", help="use the registered targeted rows (machinery check)")
    a = ap.parse_args(argv)
    if bool(a.fix_run) == bool(a.simulate):
        die("give --fix-run DIR or --simulate")

    rcfg = json.load(open(os.path.join(P33_RUN, "manifests", "run_config.json")))
    rcfg = rcfg.get("config", rcfg)
    tolerance = float(rcfg["h5"]["low_risk_tolerance"])
    before = {(r["model"], r["site_id"]): float(r["m_seq"]) < 0
              for r in read_csv(os.path.join(P33_RUN, "csv", "arm_a_long.csv"))
              if r["status"] == "ok" and r["condition"] == "rule"}
    reg_rows = list(jsonl(os.path.join(P33_RUN, "merged", "h5.jsonl")))
    tpl = {g: sorted({r["template"] for r in reg_rows if r["family"] == g and r.get("status") == "ok"
                      and (r["model"], r["orig_site_id"]) in before}) for g in GRAMMARS}
    checks: list[str] = []

    # 1. D13's registered test, reproduced exactly
    reg_acc = accumulate(reg_rows, before)
    reg_fam, _, _ = registered_test(reg_acc, tpl, tolerance)
    d13 = {r["grammar"]: r for r in read_csv(os.path.join(P33_RUN, "analysis_addenda", "phase4_fixes",
                                                           "F2_h5_registered_test.csv"))}
    for g in GRAMMARS:
        f = reg_fam[g]
        mine = (fmt_ci(f["D"], f["D_iv"], 3), fmt_ci(f["CD"], f["CD_iv"], 3),
                "SUPPORTED" if f["supported"] else "NOT SUPPORTED")
        theirs = (d13[g]["targeted − random, per changed symbol [95% CI]"],
                  d13[g]["control degradation, targeted [95% CI]"], d13[g]["H5 as registered"])
        if mine != theirs:
            die(f"check 1: {g}: {mine} != D13's {theirs}")
    checks.append("1. D13's registered test (point, 95% interval, control degradation, verdict) reproduced "
                  "exactly for both families from Phase 3.3's merged/h5.jsonl")

    # 2. the re-run's targeted rows: the registered cells, sites and roles
    reg_t = {(r["model"], r["family"], r["lexicon"], r["orig_site_id"]): r for r in reg_rows if r["arm"] == "targeted"}
    if a.simulate:
        fix_t = dict(reg_t)
        out = tempfile.mkdtemp(prefix="h5_d15_simulate_")
    else:
        fix_rows = [r for r in jsonl(os.path.join(a.fix_run, "merged", "h5.jsonl")) if r["arm"] == "targeted"]
        fix_t = {(r["model"], r["family"], r["lexicon"], r["orig_site_id"]): r for r in fix_rows}
        out = os.path.join(P33_RUN, "analysis_addenda", "h5_d15")
    if set(fix_t) != set(reg_t):
        die(f"check 2: the re-run's targeted sites differ from the registered ones "
            f"({len(set(fix_t) - set(reg_t))} extra, {len(set(reg_t) - set(fix_t))} missing)")
    for k, r in fix_t.items():
        if sorted(r["roles_changed"]) != sorted(reg_t[k]["roles_changed"]):
            die(f"check 2: roles differ at {k}")
    checks.append(f"2. the re-run has exactly the registered {len(reg_t):,} targeted sites in "
                  f"{len({k[:3] for k in reg_t})} cells, each with its registered roles")

    # 3. the 16 cells scored as designed in the registered run must come back the same
    arms = json.load(open(os.path.join(P33_RUN, "manifests", "h5_arms.json")))["arms"]
    tgt = {k: [x for x in v if x["arm"] == "targeted"][0]["roles"] for k, v in arms.items()}
    lexicons = sorted({k[2] for k in reg_t})
    scored = {lx: tgt[f"{SCORED_BY_ALL[0]}/{lx}/{SCORED_BY_ALL[1]}"] for lx in lexicons}
    agree = sorted({k[:3] for k in reg_t if tgt[f"{k[1]}/{k[2]}/{k[0]}"] == scored[k[2]]})
    if len(agree) != 16:
        die(f"check 3: expected the 16 cells documented in D15, found {len(agree)}")
    worst, n_cmp, status_diff, sign_diff = 0.0, 0, 0, 0
    for k, r in fix_t.items():
        if k[:3] not in agree:
            continue
        o = reg_t[k]
        if r.get("status") != o.get("status"):
            status_diff += 1
            continue
        if r.get("status") == "ok":
            n_cmp += 1
            worst = max(worst, abs(float(r["m_seq"]) - float(o["m_seq"])))
            sign_diff += (float(r["m_seq"]) < 0) != (float(o["m_seq"]) < 0)
    if status_diff or sign_diff or worst >= TOL_NATS:
        die(f"check 3: in the 16 cells scored as designed, {status_diff} statuses and {sign_diff} signs differ; "
            f"largest margin difference {worst:.2e} nats (limit {TOL_NATS}): the re-run is not used (D15 item 3)")
    checks.append(f"3. in the 16 cells the registered run scored as designed, all {n_cmp:,} re-scored margins equal "
                  f"the registered ones (largest difference {worst:.1e} nats; every sign and status the same)")

    # 4. the corrected test: the re-scored targeted rows with the registered random and global rows
    cor_rows = [r for r in reg_rows if r["arm"] != "targeted"] + list(fix_t.values())
    cor_acc = accumulate(cor_rows, before)
    if set(cor_acc) != set(reg_acc):
        die("the corrected arms do not match the registered ones")
    cor_fam, by_model, by_cell = registered_test(cor_acc, tpl, tolerance)
    changed_sites = sum(1 for k, r in fix_t.items()
                        if (r.get("status"), r.get("reverted_after")) != (reg_t[k].get("status"), reg_t[k].get("reverted_after")))

    os.makedirs(out, exist_ok=True)
    fam_rows = []
    for g in GRAMMARS:
        for label, f in (("registered (D13; 84 of 100 cells scored with another model's repair)", reg_fam[g]),
                         ("corrected (D15; each model's own repair)", cor_fam[g])):
            fam_rows.append({"grammar": g, "targeted arm": label, "cells": f["cells"],
                             "targeted − random, per changed symbol [95% CI]": fmt_ci(f["D"], f["D_iv"], 3),
                             "control degradation, targeted [95% CI]": fmt_ci(f["CD"], f["CD_iv"], 3),
                             "H5 as registered": "SUPPORTED" if f["supported"] else "NOT SUPPORTED",
                             "cells where targeted beats random": f"{f['cells_targeted_beats_random']} of {f['cells']}",
                             "repaired-site part [95% CI]": fmt_ci(f["Drep"], f["Drep_iv"], 3),
                             "control-site part [95% CI]": fmt_ci(f["Dctl"], f["Dctl_iv"], 3)})
    cols = list(fam_rows[0])
    write_csv(os.path.join(out, "D15_h5_registered_test.csv"), fam_rows, cols)
    write_csv(os.path.join(out, "D15_h5_by_model.csv"), by_model, list(by_model[0]))
    write_csv(os.path.join(out, "D15_h5_by_cell.csv"), by_cell, [c for c in by_cell[0] if not c.startswith("_")])
    lines = [f"# H5 with each model's own targeted repair (deviation D15){' — SIMULATION' if a.simulate else ''}", "",
             f"Made by `phase4/scripts/h5_corrected_test_d15.py` on {datetime.date.today().isoformat()}"
             + ("; --simulate: the registered targeted rows stand in for the re-run, so the corrected result must "
                "equal the registered one." if a.simulate else f", from `{os.path.relpath(a.fix_run, REPO)}`."), "",
             "## Checks", ""] + [f"- {c}" for c in checks] + [
             "", "## The registered test, registered and corrected", "",
             "Targeted minus random reduction in reversions per changed symbol, mean over the cells of each "
             "family, with a 95% template-cluster interval (B = 2000, the draws of D13). H5 is supported when the "
             f"interval lies above 0 and the targeted arm's control degradation is at most {tolerance:.2f}.", ""]
    lines += md_table(fam_rows, cols)
    lines += ["", f"Targeted sites whose status or reversion changed between the two scorings: {changed_sites:,} of "
              f"{len(fix_t):,}.", "", "Per model (Holm over the 20 tests): `D15_h5_by_model.csv`; per cell: "
              "`D15_h5_by_cell.csv`."]
    open(os.path.join(out, "README.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("\n".join(lines))
    print(f"\n-> {out}")
    if a.simulate:
        for g in GRAMMARS:
            if fmt_ci(cor_fam[g]["D"], cor_fam[g]["D_iv"], 3) != fmt_ci(reg_fam[g]["D"], reg_fam[g]["D_iv"], 3):
                die("simulation: the corrected result differs from the registered one")
        print("SIMULATION OK: with the registered rows the corrected test equals D13's exactly")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
