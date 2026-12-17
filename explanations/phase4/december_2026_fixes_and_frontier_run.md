# December 2026: the two fixes, the frontier run, and the paper

> Written 2026-12-10, before writing the ACL 2027 paper (ARR deadline 4 January 2027). What was
> fixed, what was run, what is still running, and the commands left to run. Every number here
> comes from the files named beside it.

| | status |
|---|---|
| **D14**, the Kaplan–Meier median | **done**: code fixed, every finished run corrected |
| **D15**, H5's targeted arm | **code fixed, registered**; the re-run on Sol is **yours to start** (§2.3) |
| **The frontier run**, `dev-20261210a` | **complete** (18:28): nine models in full, Muse Spark Open without its ladder, GLM-5.3 left out; finished and drawn with the October run (§3.3–3.4); results in [`api_models_results_explained/09`](../../archive/phase4_api_models_results_explained/09_frontier_run_results.md) |
| **The paper** | template in `papers/acl2027/` (private repo `Danyal-0-1/3dom-acl2027-paper`, a submodule here); the served-model figures and the numbers in it; provisional only for H5 (D15) |
| **Related work** | scanned for September–December 2026: [`../background/related_work_update_2026-12.md`](writing/related_work_update_2026-12.md) |

---

## 1. D14: the Kaplan–Meier median, in exact arithmetic

**The fault.** The median is the first event at which the survival curve S ≤ 1/2. S was a product
of floating-point factors, so a curve reaching exactly 1/2 could come out as 0.5000000000000001,
and the median moved to the next event.

**A case small enough to check by hand** (the regression test in
`phase4/code/tests/test_d14_d15.py`): ten sites; S = 9/10 × 7/9 × 6/7 × 5/6 = 1/2 exactly at 4
examples, but the old code reported 5.

**What was done.**

1. `phase4/code/p4/analysis/kstar.py`: S is now an exact fraction. The old computation is kept as
   `kaplan_meier_median_pre_d14`, only to reproduce exported numbers.
2. `phase4/scripts/km_median_d14.py --run-dir <run>`: for each group, it first reproduces the
   exported median and its bootstrap interval with the old arithmetic, then recomputes both
   exactly.

| run | groups reproduced exactly | endpoint medians that moved | largest move |
|---|---:|---:|---|
| Phase 3.3 held-out (`heldout-20261007a`) | 84 of 84 | **14 of 42** (7 intervals) | Llama-3.2-1B, `blk`: 6.86 → 5.30 |
| Phase 4, first served run (`dev-20261023a`) | 36 of 36 | **6 of 18** | OLMo 3 7B Instruct, `dom`: 9.44 → 7.27 |

Output: each run's `analysis_addenda/km_median_d14/` (`README.md`, `km_medians_d14.csv`).
**Effect on the paper:** the `k*` ranges become `dom` 1.4–4.5 and `blk` 3.2–11.6 examples (21
checkpoints; they were 1.4–4.6 and 3.3–11.6). No verdict changes.

## 2. D15: H5's targeted arm, each model with its own repair

### 2.1 The fault

The targeted repair of a lexicon was named `<lexicon>__h5_targeted_0` whatever the model and
grammar. The cache kept only the last one prepared (Llama-3.2-1B-Instruct, `dom`), so **84 of the 100
targeted cells were scored with another model's repair**. Only 16 cells were scored as designed;
confirmed again on 2026-12-10 from `manifests/h5_arms.json`. The registered H5 test (D13) therefore
did not test H5 as designed.

### 2.2 What was done

- **The code.** `h5.py` names each repair by its role set (`repair_tag`), so every scored repair
  gets its own proof. A config can score the targeted arm alone (`h5.arms`). A regression test fails
  under the old naming: it gives the 0.5B model the 1.5B model's repair at `T_CLASS_SIGIL`.
- **The registration.** D15 is appended to `phase3_2/PREREGISTRATION.md` **before** any re-scored
  number exists. It fixes the re-run, its check and the test to apply.
  - The check: the 16 cells scored as designed must come back identical, or the re-run is not used.
- **The analysis, ready.** `phase4/scripts/h5_corrected_test_d15.py`:
  1. It reproduces D13's registered result to the digit: `dom` −0.772 [−1.963, +0.401], `blk`
     −0.041 [−1.191, +1.117].
  2. It checks the re-run's 30,300 sites, roles, and the 16 cells (4,523 margins).
  3. It applies the registered test to the corrected rows.

  Its `--simulate` mode passes.

### 2.3 To do: run it on Sol (about 1–2 A100-hours)

The code is already on GitHub: it was committed and pushed on 2026-12-10 (branch
`reorganize-2026-10-22`, commits `96179fcf`..`f62a0e1e`). Step 1 is done; start at step 2.

```bash
# 1. done 2026-12-10: the changes are committed and pushed (branch reorganize-2026-10-22)

# 2. on Sol (Duo), once: Phase 4's folder, if ~/phase4_experiment_sol does not exist yet
#    (the full first-time steps are in phase4/code/README.md, "On Sol, the first time")
cd ~/phase4_experiment_sol/repo && git pull

# 3. on Sol: the re-run
cd ~/phase4_experiment_sol/repo/phase4/code/sol
bash h5fix_d15.sh init      # copies Phase 3.3's held-out Arm A in; checks the arms equal the registered ones
bash h5fix_d15.sh submit    # nine instruct models on one A100, Qwen2.5-72B-Instruct on two
bash h5fix_d15.sh status    # until 540 of 540 cells
bash h5fix_d15.sh merge

# 4. back on the laptop: copy the run, then the corrected test
rsync -a <sol>:~/phase4_experiment_sol/results/dev-20261211-h5fix phase4/results/
run/.venv/bin/python phase4/scripts/h5_corrected_test_d15.py --fix-run phase4/results/dev-20261211-h5fix
run/.venv/bin/python phase4/scripts/paper_numbers.py --served-figures phase4/results/paper_figures_served
```

Then append D15's outcome, dated, under its entry in `phase3_2/PREREGISTRATION.md`.

## 3. The frontier run: `dev-20261210a`

### 3.1 What

Eleven frontier models served by the ASU RC API: the largest model of each lab that serves both
arms (list and probe of 2026-12-10). They run on exactly the cells of Phase 3.3's held-out run and
`dev-20261023a`.

- **Models:** Mistral Large 4 and MiMo-V2.6-Pro (~1T), Muse Spark Open (816B), Hy4 (770B),
  GLM-5.3 (~740B), Beam-1.0 (501B), MiniMax-M3 (427B), Llama 4 Maverick (~400B), Inkling-Small
  (276B), Devstral 2 (123B), gpt-oss-120b (117B).
- **Status:** exploratory, like the first served run.

Details and incidents: [`phase4/results/dev-20261210a/README.md`](../../phase4/results/dev-20261210a/README.md).

### 3.2 What to know

- **GLM-5.3 is out.** Its deployment managed 2 of 162 cells in nearly three hours. Every result
  leaves it out (`--exclude`), and the figure script refuses any other incomplete model. Kimi
  K3.1 Pro (2.8T) could not be used: it serves generation only.
- **Code changes during the run:** analysis code and tools only, never scoring code. The run's
  README lists them.
- **The served models are development models now.** A confirmatory Phase 4 test must hold out new
  material (new lexicons), as `explanations/phase4/api_models_results_explained/06` §5 proposes.

### 3.3 How it was finished (2026-12-10, 18:30 onwards)

As planned below, with three additions: fertility computed after the run without GLM-5.3
(`tools/fertility_api.py`), Muse Spark Open left out of the ladder results only
(`--exclude-ladder`: its deployment drops log-probabilities for the first 1,024 tokens of a longer
prompt), and a plot that divided by zero on GLM-5.3's two cells fixed. Details:
[`api_models_results_explained/08`](../../archive/phase4_api_models_results_explained/08_issues_and_superseded_numbers.md) §7.

The plan, as written before the run ended:

```bash
bash phase4/scripts/finalize_served_results.sh
```

It does five things:

1. exports the run;
2. re-scores 300 sites per model;
3. draws every served model of both runs beside Phase 3.3's ten instruct models, into
   `phase4/results/paper_figures_served/`, with every number checked against the exports;
4. regenerates the paper's `preamble/numbers.tex`;
5. copies the figures into `papers/acl2027/figures/` and checks them for identifying text.

Then commit and push the paper repository.

### 3.4 What it found (exploratory)

From [`api_models_results_explained/09`](../../archive/phase4_api_models_results_explained/09_frontier_run_results.md):

- **Every frontier model reverts**: with the table, `dom` 0.398–0.504 and `blk` 0.436–0.508 of
  sites, the same band as Phase 3.3's 0.5–72B models (0.400–0.523, 0.436–0.529). Size, up to
  about 1T, does not remove reversion.
- **The table helps, not enough**: +0.17 to +1.01 nats; the interval is above zero in 18 of 20
  groups (35 of 38 over all nineteen served models).
- **Worked examples switch eight of the nine measured models** (medians 1.10–8.00 `dom`,
  1.99–9.44 `blk`); **gpt-oss-120b** barely moves with the table or with 32 examples.
- **Arm B**: five models mostly write reasoning instead of a program (71–100% unparseable), so for
  them reach measures format, not reversion; the four that write programs revert at 5–15% of the
  sites they reach.
- **Mistral Large 4's deployment is not repeatable**: re-scored, 37 of 300 margins changed sign,
  by up to 44 nats. Its numbers are unreliable; it is kept and flagged, and dropping it is the
  author's decision.

## 4. What else changed

- **The figure script** (`tools/paper_figures_api.py`):
  - it takes several runs;
  - it reads D14's medians and checks each one exactly;
  - it refuses incomplete models;
  - its group labels no longer name the cluster or the service: "Local checkpoints
    (preregistered)" and "Served models (exploratory)".
- **The launcher** (`tools/run_api_local.sh`): `P4_ARRAY` selects models; `P4_NO_FERTILITY=1`
  skips fertility.
- **The paper's numbers** (`phase4/scripts/paper_numbers.py`): 51 LaTeX commands, each with its
  source file named.
- **Tests:** the Phase 4 suite passes, **244 of 244**, with 4 new tests for D14 and D15.
  `tools/verify_copy.py` finds 0 problems.
- **`tools/compare_with_phase3_3.py --real-dev`** shows exactly the two intended changes:
  - **The fake-scorer experiment:** 32 CSVs are identical. `h5_ir_proof.csv` and
    `run_completeness.csv` differ only by D15's new repair names; every score is the same.
  - **Phase 3.3's real development run rebuilt:** 17 of 19 CSVs are identical. In
    `kstar_survival.csv`, one median changes (Qwen2.5-Coder-1.5B, `dom`, all sites: 0.131 → 0.113;
    D14). In `power.csv`, the one projection built from it changes.
