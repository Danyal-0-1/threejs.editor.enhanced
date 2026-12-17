"""Phase 4's own design: its folders, environment names, preregistration, split and label.

The rest of the suite runs under Phase 3.3's registered design (phase3_3_design.py); every test
here takes it off first.
"""

from __future__ import annotations

import json
import os
import tempfile

import phase3_3_design as D

import p4
from p4 import paths
from p4.governance import freeze, registry, splits
from p4.runtime import config as CFG


def _raises(fn, exc, text):
    try:
        fn()
    except exc as e:
        assert text in str(e), str(e)
    else:
        raise AssertionError(f"expected {exc.__name__} ({text!r})")


def test_phase4_never_uses_phase3_3s_folder_even_in_a_phase3_3_shell():
    env = dict(os.environ)
    try:
        for k in list(os.environ):
            if k.startswith(("P4_", "P33_")):
                del os.environ[k]
        os.environ["HOME"] = "/home/someone"
        # a shell that sourced Phase 3.3's sol.env
        os.environ["P33_RESULTS_ROOT"] = "/home/someone/phase3-3_experiment_sol/results"
        os.environ["P33_EXPERIMENT_ROOT"] = "/home/someone/phase3-3_experiment_sol"
        assert CFG.experiment_root() == "/home/someone/phase4_experiment_sol"
        assert CFG.results_root() == "/home/someone/phase4_experiment_sol/results"
        assert CFG.code_root() == "/home/someone/phase4_experiment_sol/repo"
    finally:
        os.environ.clear()
        os.environ.update(env)


def test_no_phase3_3_environment_name_is_left_in_the_code():
    for root in (paths.PACKAGE, paths.SOL_ROOT, os.path.join(paths.CODE_ROOT, "tools")):
        for dp, _ds, fs in os.walk(root):
            for f in fs:
                if f.endswith((".py", ".sh", ".slurm", ".env")) and f != "compare_with_phase3_3.py":
                    text = open(os.path.join(dp, f), encoding="utf-8").read()
                    assert "P33_" not in text, os.path.join(dp, f)
    sol_env = open(os.path.join(paths.SOL_ROOT, "sol.env"), encoding="utf-8").read()
    assert "$HOME/phase4_experiment_sol" in sol_env and "phase3-3_experiment_sol" not in sol_env


def test_the_pipeline_reads_phase4s_own_preregistration():
    with D.phase4_design():
        assert paths.PREREGISTRATION == os.path.join(paths.REPO_ROOT, "phase4", "PREREGISTRATION.md")
        assert os.path.isfile(paths.PREREGISTRATION)


def test_a_draft_preregistration_cannot_be_frozen():
    with D.phase4_design():
        fd, tmp = tempfile.mkstemp(suffix=".md")
        os.write(fd, b"# Phase 4 preregistration\n\n**Status: DRAFT - not registered.**\n")
        os.close(fd)
        saved = paths.PREREGISTRATION
        paths.PREREGISTRATION = tmp
        try:
            _raises(lambda: freeze.build_payload("/no/run/needed", None), splits.FreezeError, "still a draft")
        finally:
            paths.PREREGISTRATION = saved


def test_phase4s_split_holds_nothing_out_yet():
    with D.phase4_design():
        assert splits.HELDOUT_LEXICONS == frozenset()
        for fam in ("dom", "blk"):
            for lx in ("d25s1", "d50s2", "d25s3", "d50s3", "d75s1a", "d75s3a"):   # Phase 3.3 dev and held-out
                assert splits.classify(fam, lx, "Qwen/Qwen2.5-Coder-7B").kind == "dev", (fam, lx)
        _raises(lambda: splits.check_access("heldout", "dom", "d75s1a", "Qwen/Qwen2.5-72B",
                                            run_dir=tempfile.mkdtemp()),
                splits.SplitViolation, "held-out stage scores held-out cells only")


PHASE4_DEV_API = {"asu-rc/olmo3-7b-instruct", "asu-rc/olmo3-32b-instruct", "asu-rc/olmo3-32b-think",
                  "asu-rc/qwen3-coder-30b-a3b-instruct", "asu-rc/gemma4-31b-it",
                  "asu-rc/deepseek-v4-1-flash", "asu-rc/qwen35-27b", "asu-rc/qwen35-122b-a10b",
                  "asu-rc/qwen35-397b-a17b",
                  # the eleven frontier models of the second development run (2026-12-10)
                  "asu-rc/mistral-large-4", "asu-rc/mimo-v2-6-pro", "asu-rc/muse-spark-open",
                  "asu-rc/hy4", "asu-rc/glm-5-3", "asu-rc/beam-1-0", "asu-rc/minimax-m3",
                  "asu-rc/llama4-maverick-17b", "asu-rc/inkling-small", "asu-rc/devstral2-123b",
                  "asu-rc/gpt-oss-120b",
                  # the twelve of the third development run (2026-12-15): size pairs within a lab,
                  # and the instruct and thinking members of the same Qwen3 weights
                  "asu-rc/glm-5-2", "asu-rc/glm-5-3-flash", "asu-rc/hy4-flash",
                  "asu-rc/mimo-v2-6-flash", "asu-rc/llama4-scout-17b", "asu-rc/inkling2-mini",
                  "asu-rc/inkling2-small", "asu-rc/qwen3-30b-a3b-instruct-2507",
                  "asu-rc/qwen3-30b-a3b-thinking-2507", "asu-rc/qwen3-235b-a22b-instruct-2507",
                  "asu-rc/qwen3-235b-a22b-thinking-2507", "asu-rc/qwen4-35b-a3b"}


def test_every_model_phase3_3_scored_is_development_and_an_unseen_model_is_not():
    with D.phase4_design():
        c = json.load(open(os.path.join(paths.CONFIGS, "phase3_3", "heldout.json")))
        # Phase 3.3's 21 models, plus the served models of Phase 4's two development runs
        assert splits.DEV_MODELS == frozenset(c.get("config", c)["models"]) | PHASE4_DEV_API
        assert all(registry.is_api(m) and registry.spec(m).size_b <= splits.MAX_SIZE_B
                   for m in PHASE4_DEV_API)
        unseen = sorted(set(registry.REGISTRY) - splits.DEV_MODELS)
        assert unseen, "the registry should still hold models Phase 3.3 never scored"
        for m in unseen:          # held-out, or above the size ceiling: either way not development
            big = registry.spec(m).size_b > splits.MAX_SIZE_B
            assert splits.classify("dom", "d50s1", m).kind == ("forbidden" if big else "heldout_model"), m
            _raises(lambda m=m: splits.check_access("dev", "dom", "d50s1", m), splits.SplitViolation,
                    "size ceiling" if big else "may touch development cells only")


def test_phase4s_label_and_frozen_source_set():
    assert p4.SCHEMA_VERSION == "p4/1"
    keys = CFG.source_hashes()
    assert "phase4/code/run.py" in keys
    assert any(k.startswith("phase4/code/p4/") for k in keys)
    assert "phase4/code/dsl/alien_syntax/src/phi.py" in keys     # the language code is frozen too


def test_the_phase3_3_design_is_exactly_the_frozen_split():
    src = open(os.path.join(paths.REPO_ROOT, "phase3_2", "sol", "src", "p33", "splits.py"),
               encoding="utf-8").read()
    block = src[src.index("DEV_FAMILIES = "):src.index("class SplitViolation")]
    ns: dict = {}
    exec(block, {"frozenset": frozenset}, ns)
    names = {k for k in ns if not k.startswith("__")}
    assert names == set(D.SPLIT), sorted(names ^ set(D.SPLIT))
    for k, v in D.SPLIT.items():
        assert ns[k] == v, k


def test_phase4s_configs_only_touch_cells_their_stage_allows():
    """Every config at the top of configs/ is Phase 4's: its stage comes from its name
    (smoke*, dev*, heldout*), and each of its cells must be allowed by Phase 4's split."""
    with D.phase4_design():
        found = 0
        for f in sorted(os.listdir(paths.CONFIGS)):
            if not f.endswith(".json"):
                continue
            stage = next(s for s in ("smoke", "dev", "heldout") if f.startswith(s))
            c = json.load(open(os.path.join(paths.CONFIGS, f)))
            c = c.get("config", c)
            for fam in c["families"]:
                for lx in c["lexicons"]:
                    for m in c["models"]:
                        kind = splits.classify(fam, lx, m).kind
                        assert kind in splits._ALLOWED[stage], (f, fam, lx, m, kind)
            found += 1
        assert found >= 1


def test_phase4s_jobs_and_their_logs_are_named_p4():
    """squeue, `scancel --name` and the log files (%x) must never mix the two phases."""
    submit = open(os.path.join(paths.SOL_ROOT, "submit.sh"), encoding="utf-8").read()
    assert '--job-name="p4-$JOB"' in submit
    assert "p33-" not in submit


def test_every_experiments_rows_carry_phase4s_label():
    """Arm B and H5 once wrote Phase 3.3's label ("p33/1") into their rows, whatever the run."""
    import test_e2e
    _cfg, rd, _pins, _st = test_e2e._dev_run()
    for exp in ("arm_a", "primary", "armb", "h5"):
        rows = [json.loads(x) for x in open(os.path.join(rd, "merged", f"{exp}.jsonl")) if x.strip()]
        assert rows and {r["schema_version"] for r in rows} == {p4.SCHEMA_VERSION}, exp


def test_the_plain_language_report_counts_what_the_table_did():
    """It used to say "handing over the glossary barely changes what gets written" whatever the
    intervals were; the sentence now gives the counts from rule_effect.csv."""
    import csv
    from run_tests import needs
    needs("matplotlib")
    import test_e2e
    from p4.reporting import export, reports
    cfg, rd, _pins, _st = test_e2e._dev_run()
    export.export_all(rd, cfg)
    rp = reports.make_all(rd, cfg)
    text = open(rp["PLAIN_LANGUAGE_RESULTS"], encoding="utf-8").read()
    eff = [r for r in csv.DictReader(open(os.path.join(rd, "csv", "rule_effect.csv")))
           if r["record_type"] == "rule_effect" and r["stratum"] == "ALL" and r["control"] == "norule"]
    pos = sum(1 for r in eff if r["ci_lo"] and float(r["ci_lo"]) > 0)
    assert "barely changes" not in text
    assert f"helps) in **{pos} of {len(eff)}**" in text, text
