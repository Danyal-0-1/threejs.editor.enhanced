#!/usr/bin/env python3
"""paper_numbers.py: every number the paper states, as a LaTeX command, from the results files.

    run/.venv/bin/python phase4/scripts/paper_numbers.py --served-figures <paper_figures folder of the served runs>
                                                         [--out papers/acl2027/preamble/numbers.tex]

Each command is computed here from a result table (never typed), with its source named beside it,
so a corrected result changes the text everywhere at once (\\input by the paper's preamble/macros.tex).

SOURCES
  Phase 3.3, the preregistered held-out run (phase3_3/sol_results/heldout-20261007a/analysis_addenda/):
    paper_figures/tables/  C1_reversion, C2_rule_effect, T2_h4, C3_generation, C4_scale_D11,
                           T3b_first_vs_lasting_switch, T4b_repaired_sites
    exploratory/           cross_family_h4_summary (inheritance), wobble_size (relapses)
    km_median_d14/         the Kaplan-Meier medians corrected by deviation D14
    phase4_fixes/          F2: H5's registered test (D13); h5_d15/ when deviation D15's re-run exists
  Phase 4, the served models (exploratory): the tables of phase4/code/tools/paper_figures_api.py
    (T1_models, T2_reversion, T3_rule_effect, T4_adaptation, T5_generation), given by --served-figures.

Macro names contain no digits (TeX does not allow them): "Hfour", not "H4".
"""

from __future__ import annotations

import argparse
import csv
import datetime
import hashlib
import os
import re
import statistics as st
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
P33 = os.path.join(REPO, "phase3_3", "sol_results", "heldout-20261007a", "analysis_addenda")
NUM = re.compile(r"[-+−]?\d+(?:\.\d+)?")


def die(msg):
    raise SystemExit(f"REFUSED: {msg}")


INPUTS: dict[str, str] = {}


def rows(path):
    if not os.path.exists(path):
        die(f"{path} is missing")
    INPUTS[os.path.relpath(path, REPO)] = hashlib.sha256(open(path, "rb").read()).hexdigest()[:16]
    with open(path, encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def nums(s: str) -> list[float]:
    return [float(x.replace("−", "-")) for x in NUM.findall(s or "")]


def pct(x, d=1):
    return f"{100 * x:.{d}f}\\%"


def rng(vals, d=2, sign=False, unit=""):
    f = (lambda v: f"{v:+.{d}f}") if sign else (lambda v: f"{v:.{d}f}")
    return f"{f(min(vals))}--{f(max(vals))}{unit}"


def texnum(v: str) -> str:
    """Signed numbers in math mode ($-0.77$), so the minus is a minus; '--' ranges kept."""
    v = v.replace("--", "\x00")
    v = re.sub(r"(?<![\d$])([+-])(\d+(?:\.\d+)?)", r"$\1\2$", v)
    return v.replace("\x00", "--")


def ci(s: str, d=2):
    """'+0.388 [+0.361, +0.412]' -> '$+0.39$ [$+0.36$, $+0.41$]'-style text for the prose."""
    p, lo, hi = nums(s)[:3]
    return f"{p:+.{d}f} [{lo:+.{d}f}, {hi:+.{d}f}]"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--served-figures", required=True,
                    help="the paper_figures folder of the served-model run(s) (paper_figures_api.py --out)")
    ap.add_argument("--out", default=os.path.join(REPO, "papers", "acl2027", "preamble", "numbers.tex"))
    ap.add_argument("--provisional", default="",
                    help="a note to print in the file's header when some results are not final")
    a = ap.parse_args(argv)
    M: list[tuple[str, str, str]] = []           # (name, value, source)

    def m(name, value, source):
        if not re.fullmatch(r"[A-Za-z]+", name):
            die(f"macro name {name!r} must be letters only")
        M.append((name, str(value), source))

    T = lambda name: os.path.join(P33, "paper_figures", "tables", f"{name}.csv")  # noqa: E731

    # ---------------- the design --------------------------------------------------------
    t2 = rows(T("T2_h4"))
    c1 = rows(T("C1_reversion"))
    m("NumCheckpoints", len(c1), "C1_reversion: one row per checkpoint")
    m("NumPairs", len({r["pair"] for r in t2}), "T2_h4: base/instruct pairs")
    m("NumSitesPerGrammar", f"{int(t2[0]['sites']):,}".replace(",", "{,}"), "T2_h4: sites per grammar")

    # ---------------- reversion with and without the table (claims B, C) -----------------
    w = [nums(r[f"{g} with table"])[0] for r in c1 for g in ("dom", "blk")]
    wo = [nums(r[f"{g} without"])[0] for r in c1 for g in ("dom", "blk")]
    m("RevWithTableRange", rng(w, 3), "C1_reversion: with the table, 21 checkpoints x 2 grammars")
    m("RevWithTablePctRange", f"{100 * min(w):.0f}--{100 * max(w):.0f}\\%", "C1_reversion")
    m("RevWithoutTablePctRange", f"{100 * min(wo):.0f}--{100 * max(wo):.0f}\\%", "C1_reversion: without the table")
    lower = sum(1 for r in c1 for g in ("dom", "blk") if nums(r[f"{g} with table"])[0] < nums(r[f"{g} without"])[0])
    m("TableLowersRev", f"{lower} of {2 * len(c1)}", "C1_reversion: groups where the table lowers reversion")
    c2 = rows(T("C2_rule_effect"))
    eff = [nums(r[f"{g} vs without"])[0] for r in c2 for g in ("dom", "blk")]
    m("RuleEffectRange", f"{min(eff):+.2f} to {max(eff):+.2f}", "C2_rule_effect: vs without, nats")
    pos = sum(int(r[c].split("/")[0]) for r in c2 for c in r if c.endswith("lexicons with CI > 0"))
    tot = sum(int(r[c].split("/")[1]) for r in c2 for c in r if c.endswith("lexicons with CI > 0"))
    m("RuleEffectLexiconsPositive", f"{pos} of {tot}", "C2_rule_effect: per-lexicon intervals above 0, both controls")

    # ---------------- H4, confirmatory (claim A) ------------------------------------------
    au = [nums(r["AUROC [95% CI]"])[0] for r in t2]
    m("HfourAurocRange", rng(au, 2), "T2_h4: AUROC, 10 pairs x 2 grammars")
    met = sum(1 for r in t2 if r["C1"] == "MET" and r["C2"] == "MET")
    m("HfourGroupsMet", f"{met} of {len(t2)}", "T2_h4: C1 and C2 met")
    d1 = [nums(r["Δ vs identity (C1)"])[0] for r in t2]
    d2 = [nums(r["Δ vs length (C2)"])[0] for r in t2]
    m("HfourDeltaIdentityRange", rng(d1, 2, sign=True), "T2_h4: AUROC minus identity baseline")
    m("HfourDeltaLengthRange", rng(d2, 2, sign=True), "T2_h4: AUROC minus length baseline")
    drole = [nums(r["Δ vs role-level"]) for r in t2]
    m("HfourBeatsRoleLevel", f"{sum(1 for x in drole if x[0] > 0)} of {len(drole)}", "T2_h4: AUROC above role-level")
    m("HfourBeatsRoleLevelCI", f"{sum(1 for x in drole if x[1] > 0)} of {len(drole)}", "T2_h4: interval above 0")

    # ---------------- inheritance, exploratory (claim A') -------------------------------
    cf = rows(os.path.join(P33, "exploratory", "cross_family_h4_summary.csv"))
    om = [nums(r["own − consensus [95% CI]"]) for r in cf]
    m("OwnMinusConsensusRange", f"{min(x[0] for x in om):+.2f} to {max(x[0] for x in om):+.2f}", "cross_family_h4_summary")
    m("OwnMinusConsensusMedian", f"{st.median(x[0] for x in om):+.2f}", "cross_family_h4_summary")
    m("OwnMinusConsensusPositive", f"{sum(1 for x in om if x[1] > 0)} of {len(om)}", "cross_family_h4_summary: interval above 0")
    share = [nums(r["share of own signal reached by consensus"])[0] for r in cf]
    m("ConsensusShareMedian", f"{st.median(share):.0f}\\%", "cross_family_h4_summary: share of own signal")

    # ---------------- scale, D11 (claims B', E) -----------------------------------------
    for r in rows(os.path.join(P33, "d11_scale", "scale_analysis.csv")):      # full precision
        tag = {"reversion": "Rev", "h4_auroc": "Auroc"}[r["outcome"]]
        if r["kind"] in ("instruct", "pair"):
            m(f"ScaleSlope{tag}{r['family'].capitalize()}",
              f"{float(r['slope_per_log10_size']):+.3f} [{float(r['ci_lo']):+.3f}, {float(r['ci_hi']):+.3f}]",
              f"d11_scale/scale_analysis: {r['outcome']}, {r['kind']}, slope per tenfold size (D11)")

    # ---------------- adaptation, D14-corrected (claim D) --------------------------------
    km = [r for r in rows(os.path.join(P33, "km_median_d14", "km_medians_d14.csv")) if r["population"] == "INITIALLY_WRONG"]
    for g in ("dom", "blk"):
        v = [float(r["km_median_d14"]) for r in km if r["family"] == g and r["km_median_d14"] != "NOT REACHED"]
        m(f"KmMedianRange{g.capitalize()}", rng(v, 1), f"km_medians_d14: 21 checkpoints, {g} (D14)")
    n_wrong = sum(int(r["n"]) for r in km)
    n_cens = sum(int(r["n_censored"]) for r in km)
    m("KmCensoredPct", f"{100 * n_cens / n_wrong:.0f}\\%", "km_medians_d14: initially wrong sites never switched within 32")
    moved = sum(1 for r in km if r["median_moved"] == "True")
    m("KmMediansMovedByDfourteen", f"{moved} of {len(km)}", "km_medians_d14: medians D14 moved")
    t3b = rows(T("T3b_first_vs_lasting_switch"))
    for r in t3b:
        g = r["grammar"].capitalize()
        m(f"FirstSwitchMedian{g}", f"{float(r['median first switch, among those (examples)']):.2f}", "T3b: among sites that switch")
        m(f"LastingSwitchMedian{g}", r["median rung it holds from, among those"], "T3b: among sites whose switch holds")
    wb = rows(os.path.join(P33, "exploratory", "wobble_size.csv"))
    fell = sum(int(r["switched sites that fall back below 0"].split("/")[0]) for r in wb)
    sw = sum(int(r["switched sites that fall back below 0"].split("/")[1].split()[0]) for r in wb)
    m("RelapsePct", f"{100 * fell / sw:.0f}\\%", "wobble_size: switched sites that fall back below 0, pooled")

    # ---------------- generation, Arm B (claim F) ----------------------------------------
    c3 = rows(T("C3_generation"))
    reached = sum(int(r["reached / sites"].split("/")[0]) for r in c3)
    sites = sum(int(r["reached / sites"].split("/")[1]) for r in c3)
    rev = sum(int(r["reverted / reached"].split("/")[0]) for r in c3)
    m("GenReachPct", pct(reached / sites), "C3_generation: reached sites, pooled over instruct models")
    m("GenRevertGivenReachPct", pct(rev / reached), "C3_generation: old spelling given reached, pooled")

    # ---------------- repair (claims G, G') ----------------------------------------------
    t4b = {r["arm"]: r for r in rows(T("T4b_repaired_sites"))}
    g_ = t4b["global"]
    m("CompleteRespellBeforePct", re.search(r"\(([\d.]+)%\)", g_["reverting before"]).group(1) + "\\%", "T4b: global arm")
    m("CompleteRespellAfterPct", re.search(r"\(([\d.]+)%\)", g_["reverting after"]).group(1) + "\\%", "T4b: global arm")
    m("CompleteRespellSilentAfter", g_["silent after"].split()[0], "T4b: global arm, silent errors after")
    f2 = {r["grammar"]: r for r in rows(os.path.join(P33, "phase4_fixes", "F2_h5_registered_test.csv"))}
    for g in ("dom", "blk"):
        m(f"HfiveRegistered{g.capitalize()}", ci(f2[g]["targeted − random, per changed symbol [95% CI]"]),
          "phase4_fixes/F2 (D13): targeted minus random per changed symbol, 84 of 100 cells mis-scored (D15)")
    d15 = os.path.join(P33, "h5_d15", "D15_h5_registered_test.csv")
    if os.path.exists(d15):
        for r in rows(d15):
            if r["targeted arm"].startswith("corrected"):
                g = r["grammar"].capitalize()
                m(f"HfiveCorrected{g}", ci(r["targeted − random, per changed symbol [95% CI]"]), "h5_d15 (D15): corrected")
                m(f"HfiveCorrectedVerdict{g}", r["H5 as registered"], "h5_d15 (D15)")
    else:
        for g in ("Dom", "Blk"):
            m(f"HfiveCorrected{g}", "\\todo{D15 re-run pending}", "h5_d15 does not exist yet")

    # ---------------- served models, exploratory -----------------------------------------
    sf = a.served_figures
    t1 = [r for r in rows(os.path.join(sf, "tables", "T1_models.csv")) if r["phase"] == "4"]
    sizes = [float(r["parameters_B"]) for r in t1]
    m("NumServed", len(t1), "served T1_models")
    size = lambda b: f"{b / 1000:g}T" if b >= 1000 else f"{b:g}B"     # the ~1T models are listed as 1000B
    m("ServedSizeRange", f"{size(min(sizes))}--{size(max(sizes))}", "served T1_models: total parameters")
    m("NumServedFamilies", len({r["family"] for r in t1}),
      "served T1_models: model families, not labs (Qwen3-Coder and Qwen3.5 are one lab's, as are Mistral Large and Devstral 2)")
    t2s = [r for r in rows(os.path.join(sf, "tables", "T2_reversion.csv")) if r["phase"] == "4"]
    sw_ = [float(r["reversion_rate"]) for r in t2s if r["condition"] == "rule"]
    m("ServedRevWithTablePctRange", f"{100 * min(sw_):.0f}--{100 * max(sw_):.0f}\\%", "served T2_reversion: with the table")
    t3s = [r for r in rows(os.path.join(sf, "tables", "T3_rule_effect.csv")) if r["phase"] == "4" and r["control"] == "norule"]
    se = [float(r["mean_rule_effect"]) for r in t3s]
    m("ServedRuleEffectRange", f"{min(se):+.2f} to {max(se):+.2f}", "served T3_rule_effect: vs without, nats")
    m("ServedRuleEffectPositive", f"{sum(1 for r in t3s if r['excludes_zero'] == 'True' and float(r['mean_rule_effect']) > 0)} "
      f"of {len(t3s)}", "served T3_rule_effect: intervals above 0")
    t4s = [r for r in rows(os.path.join(sf, "tables", "T4_adaptation.csv")) if r["phase"] == "4"]
    for g in ("dom", "blk"):
        v = [float(r["km_median"]) for r in t4s if r["grammar"] == g and NUM.fullmatch(r["km_median"] or "x")]
        m(f"ServedKmMedianRange{g.capitalize()}", rng(v, 1), f"served T4_adaptation: {g} (exact, D14)")

    # ---------------- write -------------------------------------------------------------
    lines = ["% ============================================================================",
             "%  preamble/numbers.tex: GENERATED by phase4/scripts/paper_numbers.py. Do not edit:",
             "%  re-run the script after any result changes. Every command names its source.",
             f"%  Made {datetime.datetime.now().isoformat(timespec='minutes')}.",
             f"%  Served-model tables: {os.path.relpath(sf, REPO)}"]
    if a.provisional:
        lines.append(f"%  PROVISIONAL: {a.provisional}")
    lines += ["% ============================================================================", ""]
    for name, value, src in M:
        value = texnum(value)
        lines.append(f"\\newcommand{{\\{name}}}{{{value}\\xspace}}  % {src}")
    lines += ["", "% inputs (sha256, first 16 hex digits):"] + [f"%   {k}: {v}" for k, v in sorted(INPUTS.items())]
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    open(a.out, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print(f"{len(M)} commands -> {a.out}")
    for name, value, _ in M:
        print(f"  \\{name:30s} {value}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
