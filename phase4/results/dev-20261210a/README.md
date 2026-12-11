# `dev-20261210a`: Phase 4's second development run, the frontier served models

**Status: COMPLETE** (2026-12-10), with two exceptions, both left out by name:

- **nine models: every cell** (222 of 222 each);
- **Muse Spark Open: every cell but its ladder** (212 of 222): its deployment returns no
  log-probabilities for the first 1,024 tokens of a longer prompt, so the scorer refused the
  ladder's 10 cells. Its Arm A and Arm B are complete;
- **GLM-5.3: stopped** (2 of 222): its deployment did not answer in time.

`validate` says INCOMPLETE for exactly those two; the figure script refuses any other gap.
Exploratory, like `dev-20261023a`: the Phase 4 preregistration is still a draft.

**Results:** [`explanations/phase4/api_models_results_explained/09_frontier_run_results.md`](../../../explanations/phase4/api_models_results_explained/09_frontier_run_results.md)
(every number, with both served runs together); figures and tables in
[`../paper_figures_served/`](../paper_figures_served/) (open `CAPTIONS.md` first).

## What it scores

Eleven frontier models served by the ASU RC LLM API, on **exactly the cells of Phase 3.3's held-out
run** and of `dev-20261023a`: both grammar families × the five held-out lexicons, every site (1,515
per grammar), the same prompts, ladder (0–32 examples, 400 sites, three paraphrases), Arm B and
seeds. Config: [`phase4/code/configs/dev_api_frontier.json`](../../code/configs/dev_api_frontier.json)
(hash `56285906b8ca`). Chosen from the API's list and probe of 2026-12-10
([`configs/voyager/*_2026-12-10.*`](../../code/configs/voyager/)): the largest model of each lab that
serves both arms.

| index | model | total / active parameters | served as | status |
|---:|---|---|---|---|
| 0 | Mistral Large 4 | ~1T / 52B | mxfp4 | complete |
| 1 | MiMo-V2.6-Pro | ~1T / 42B | mxfp4 | complete |
| 2 | Muse Spark Open | 816B / 42B | mxfp4 | complete **except the ladder** (10 cells refused: see below) |
| 3 | Hy4 | 770B / 49B | mxfp4 | complete |
| 4 | GLM-5.3 | ~740B | mxfp4 | **stopped**: 2 of 162 Arm A cells in 2 h 49 min |
| 5 | Beam-1.0 | 501B / 23B | fp8 | complete |
| 6 | MiniMax-M3 | 427B / 23B | listed fp8; the deployment is named `-mxfp4` | complete |
| 7 | Llama 4 Maverick | ~400B / 17B | fp8 | complete |
| 8 | Inkling-Small | 276B / 12B | bf16 | complete |
| 9 | Devstral 2 123B | 123B | fp8 | complete |
| 10 | gpt-oss-120b | 117B / 5.1B | mxfp4 | complete |

The Kimi models (K3.1 Pro, 2.8T; K2.7 Code, 1T) were probed but serve Arm B only (no prompt
log-probabilities), so they are not in the run. Pins: `phase4/results/model_pins.json`
(`pinned_utc` 2026-12-10T16:17Z).

## What happened (times MST)

| when | what | effect |
|---|---|---|
| 09:17 | `run_api_local.sh` launched all eleven, two cells at a time each (`P4_API_CELL_WORKERS=2`) | preflight PASS, 110 cells allowed |
| 09:18–12:07 | **GLM-5.3** timed out (150 s) request after request, retrying up to 4 of 8 times | 2 Arm A cells in 2 h 49 min; stopped at 12:07 (SIGTERM, then SIGKILL). Left out of every result (`--exclude asu-rc/glm-5-3`) |
| 09:43 | a mistaken `kill` (its `pgrep` pattern matched the shell running it) ended the driver script and the Claude Code session; the ten other model processes ended with it | no data lost: finished cells are atomic; unfinished cells were redone on resume |
| 12:09 | relaunched, detached (`setsid`), with `P4_ARRAY` (new in `run_api_local.sh`): models 0, 1, 5–10 with two cells at a time; models 2 and 3 (the slowest) with three | resumed from 374 finished cells; logs `logs/local_driver_2.log`, `local_driver_3.log` |
| 15:03–15:23 | **Muse Spark Open's 10 ladder cells were refused** by the scorer: `position 1 has no log-probability for its own token` (`checkpoints/primary/*.failed.json`) | its ladder ended PARTIAL (exit 3); its Arm A, paraphrase cells and Arm B finished |
| ~17:00 | the cause, probed by hand (prompts of a repeated line, through the pipeline's scorer): Muse's deployment returns **no prompt log-probabilities for the first 1,024 × ⌊n/1,024⌋ tokens** of an n-token prompt: 180 tokens → none missing; 1,080 → positions 1–1,024 missing; 2,160 → 1–2,048; 4,500 → 1–4,096; 18,000 → 1–17,408 | not transient: a re-run would fail the same way. The ladder's prompts carry up to 32 worked examples and pass 1,024 tokens. Every finished cell had every value present (the scorer checks each one), so Muse's Arm A and Arm B are sound. **Muse is left out of the ladder results only** (`--exclude-ladder`) |
| 13:11–18:28 | the models finished, in order: Llama 4 Maverick 13:11, Devstral 2 13:54, gpt-oss-120b 13:57, Muse Spark Open 16:00, MiMo-V2.6-Pro 16:05, Mistral Large 4 17:18, Beam-1.0 17:31, MiniMax-M3 18:06, Hy4 18:15, Inkling-Small 18:28 | 9 models 222 of 222 cells; Muse 212 of 222 (its 10 ladder cells); GLM-5.3 2 of 222 |
| 18:30–18:37 | fertility for the ten models kept, through the API (`tools/fertility_api.py`, new: the same rows as `run.py dev fertility`, models side by side, GLM-5.3 left out) | `manifests/fertility.json`, `manifests/fertility_provenance.json`, `logs/fertility_api.log` |

**Logs.** The relaunch overwrote `logs/local_task_<i>.log` for the ten relaunched models, so their
first-launch retry counts are lost; `local_task_4.log` (GLM-5.3) and `local_driver.log` are the
first launch's. **Fertility** was skipped during the run (`P4_NO_FERTILITY=1`: `run.py dev fertility`
needs every model, GLM-5.3 included) and computed after it, without GLM-5.3, by
`tools/fertility_api.py`.

**Code changed during the run** (none of it is scoring code, so no measurement changed; the job
manifests' `source_hashes` record which version each job saw): `p4/analysis/kstar.py` (D14, exact
Kaplan–Meier median), `p4/experiments/h5.py` (D15; H5 does not run for served models),
`tools/run_api_local.sh` (`P4_ARRAY`, `P4_NO_FERTILITY`), `tools/paper_figures_api.py` and
`tools/retest_api.py` (several runs, `--exclude`). `registry.py` and `splits.py` gained the models and
the 1000B ceiling before the launch.

## How it was finished

| when | what | effect |
|---|---|---|
| 18:38 | `bash phase4/scripts/finalize_served_results.sh` | the merge and the 19 CSVs were written; the diagnostic plots then divided by zero on GLM-5.3's two cells (`plots.margin_distributions`) |
| 18:58–19:18 | the plot fixed (empty groups are skipped); `run.py dev analyze` again | 19 CSVs, 24 plots, 10 reports |
| 19:19–19:37 | `SKIP_EXPORT=1 bash phase4/scripts/finalize_served_results.sh`: validate, the re-test, the figures, the paper's numbers, the copies | `validate`: INCOMPLETE for GLM-5.3 and Muse Spark Open's ladder only, as expected; re-test in `analysis_addenda/retest/`; figures in `../paper_figures_served/`; log `logs/finalize.log` |
| 19:40 | the figures drawn again (the re-test axis now reaches Mistral Large 4's largest change, 43.7 nats), the paper's numbers and the copies redone | the same numbers; `\ServedSizeRange` now reads 7B--1T |

**The re-test found one deployment that is not repeatable:** Mistral Large 4's (37 of 300 margins
changed sign, by up to 43.7 nats). Its numbers are kept and flagged; see
[`09 §8`](../../../explanations/phase4/api_models_results_explained/09_frontier_run_results.md#8-precision-rounding-ties-and-re-scoring).

**Stored gzipped:** `merged/arm_a.jsonl` is over GitHub's 100 MB limit (see
[`../README.md`](../README.md), "Files stored gzipped").
