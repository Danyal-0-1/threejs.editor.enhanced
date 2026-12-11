"""Deviations D14 and D15 (2026-12-10).

D14: the Kaplan-Meier median is computed in exact arithmetic.
D15: in H5, every model is scored with ITS OWN targeted repair (each repair named by its roles),
     and a run can score the targeted arm alone (`h5.arms`).
"""

from __future__ import annotations

import json
import os

import _helpers as H
import phi as P

from p4.analysis import kstar
from p4.experiments import h5, pipeline as PL
from p4.scoring.fakes import FakeScorer


def test_d14_km_median_is_exact_when_survival_reaches_one_half():
    # S = 9/10 * 7/9 * 6/7 * 5/6 = 1/2 exactly at t = 4. In floating point the product is
    # 0.5000000000000001, and the code before D14 reported the next event, 5.
    t = [5, 6, 2, 3, 5, 1, 4, 6, 4, 2]
    e = [True, False, True, True, False, True, True, True, False, True]
    km = kstar.kaplan_meier(t, e, population="x")
    assert km.median == 4
    assert kstar.kaplan_meier_median_pre_d14(t, e) == 5          # the fault D14 corrects
    assert [(x, round(s, 12)) for x, s in km.curve] == [
        (0.0, 1.0), (1, 0.9), (2, 0.7), (3, 0.6), (4, 0.5), (5, 0.375), (6, 0.1875)]
    assert (km.n, km.n_events, km.n_censored) == (10, 7, 3)


def test_d14_nothing_changes_when_survival_never_sits_on_one_half():
    t, e = [1, 2, 3, 4, 5], [True, True, True, True, True]          # 4/5, 3/5, 2/5, ...
    assert kstar.kaplan_meier(t, e, population="x").median == 3 == kstar.kaplan_meier_median_pre_d14(t, e)
    assert kstar.kaplan_meier([32, 32], [False, False], population="x").median is None


def _write_base_risk(rd: str, fam: str, lx: str, risky: dict[str, list[str]], roles: list[str]):
    os.makedirs(os.path.join(rd, "merged"), exist_ok=True)
    os.makedirs(os.path.join(rd, "manifests"), exist_ok=True)
    with open(os.path.join(rd, "merged", "arm_a.jsonl"), "w", encoding="utf-8") as fh:
        for base, rs in risky.items():
            for t in roles:
                fh.write(json.dumps({"model": base, "condition": "rule", "status": "ok",
                                     "family": fam, "lexicon": lx, "terminal": t,
                                     "m_seq": -5.0 if t in rs else 1.0}) + "\n")


def test_d15_each_model_is_scored_with_its_own_targeted_repair():
    inst = ["Qwen/Qwen2.5-Coder-0.5B-Instruct", "Qwen/Qwen2.5-Coder-1.5B-Instruct"]
    cfg = H.small_cfg(run_id="dev-d15", models=inst, lexicons=("d75s1a",))
    rd = os.path.join(H.tmpdir(), cfg.run_id)
    cands = h5.remapped_roles(PL.phi("d75s1a"))
    assert len(cands) >= 6
    # the two base models find DIFFERENT roles riskiest, so the targeted repairs differ
    risky = {"Qwen/Qwen2.5-Coder-0.5B": cands[:3], "Qwen/Qwen2.5-Coder-1.5B": cands[-3:]}
    _write_base_risk(rd, "dom", "d75s1a", risky, cands)
    out = h5.prepare(cfg, rd)
    beta = P.load_candidate(h5.REPAIR_SOURCE)
    names = set()
    for m, base in zip(inst, risky):
        tgt = [a for a in out["arms"][f"dom/d75s1a/{m}"] if a["arm"] == "targeted"]
        assert len(tgt) == 1 and tgt[0]["roles"] == sorted(risky[base])
        L2 = PL.phi(tgt[0]["repaired_phi"])          # the lexicon score_h5_cell scores with
        for t in cands:
            assert (L2.spelling(t) == beta.spelling(t)) == (t in risky[base]), (m, t)
        names.add(tgt[0]["repaired_phi"])
    assert len(names) == 2                             # before D15 both shared one name
    # every scored repair has its own proof (before D15 only the first of each name had one)
    assert {f"d75s1a/{n.split('__', 1)[1]}" for n in names} <= set(out["proofs"])
    assert all(p["passed"] for p in out["proofs"].values())


def test_d15_a_run_can_score_the_targeted_arm_alone():
    cfg = H.small_cfg(run_id="dev-d15-targeted", site_limit=16)
    cfg.h5["arms"] = ["targeted"]
    rd = os.path.join(H.tmpdir(), cfg.run_id)
    pins = H.fake_pins(cfg)
    assert PL.run(cfg, rd, "arm_a", scorer_factory=lambda m: FakeScorer(m), pins=pins) == "COMPLETE"
    PL.merge(cfg, rd, "arm_a", pins=pins)
    h5.prepare(cfg, rd)
    assert PL.run(cfg, rd, "h5", scorer_factory=lambda m: FakeScorer(m), pins=pins) == "COMPLETE"
    rows = PL.merge(cfg, rd, "h5", pins=pins).rows
    assert rows and {r["arm"] for r in rows} == {"targeted"}
    assert all(r["repaired_phi"].split("__", 1)[1].startswith("h5_targeted_0_") for r in rows)
