# `dev-20261215a`: Phase 4's third development run, size and reasoning pairs

**Status: COMPLETE.** All 12 models scored all 222 cells (162 Arm A, 40 ladder, 20 Arm B):
2026-12-15 08:59 MST to 2026-12-16 08:55 MST, with the laptop asleep from 17:28 to 08:36 (the
lid was closed; the last model, Hy4-Flash, resumed by itself). No cell is missing, failed or
quarantined; none of its models is left out of any result. Drawn with the two earlier served runs
and Phase 3.3 in [`../paper_final/`](../paper_final/README.md).

Exploratory, like `dev-20261023a` and `dev-20261210a`: the Phase 4 preregistration is still a
draft.

## What it scores

Twelve models served by the ASU RC API, chosen to add **comparisons**, not rows (list and probe of
2026-12-15: [`phase4/code/configs/voyager/`](../../code/configs/voyager/)):

| model | total | active | served as | why |
|---|---:|---:|---|---|
| GLM-5.2 | ~740B | – | mxfp4 | the GLM lab (GLM-5.3 did not answer the probe, as it barely answered on 2026-12-10) |
| GLM-5.3-Flash | 320B | 18B | fp8 | the smaller GLM, beside GLM-5.2 |
| Hy4-Flash | 220B | 12B | fp8 | the smaller Hy4, beside Hy4 (770B, `dev-20261210a`) |
| MiMo-V2.6-Flash | 309B | 15B | mxfp4 | the smaller MiMo, beside MiMo-V2.6-Pro (about 1T) |
| Llama 4 Scout | 109B | 17B | bf16 | the smaller Llama 4, beside Maverick (400B) |
| Inkling 2 Mini | 26B | 3.4B | bf16 | both sizes of a lab new to the service |
| Inkling 2 Small | 594B | 17B | nvfp4 | (the same) |
| Qwen3 30B-A3B Instruct | 30B | 3B | – | both sizes of Qwen3, instruct |
| Qwen3 235B-A22B Instruct | 235B | 22B | – | (the same) |
| Qwen3 30B-A3B Thinking | 30B | 3B | – | the thinking member of the same weights |
| Qwen3 235B-A22B Thinking | 235B | 22B | – | (the same) |
| Qwen4 35B-A3B | 35B | 3B | bf16 | the newest Qwen |

**Cells:** exactly those of Phase 3.3's held-out run and of the two earlier served runs: both
grammar families × the five held-out lexicons, every site; Arm A (three conditions), the ladder
(400 sites × 0–32 worked examples, and 3 prompt paraphrases) and Arm B. Config
[`phase4/code/configs/dev_api_pairs.json`](../../code/configs/dev_api_pairs.json) (hash
`4da082c57a39`): the frontier run's settings and seeds, with only `models` and `note` changed.

## What happened (times MST; 2026-12-15 unless marked)

| when | what | effect |
|---|---|---|
| 08:49–08:57 | list and probe (`voyager_models.py`): 58 models, 44 of them text; 13 probed | 12 serve both arms; GLM-5.3 did not answer. Since 2026-12-10 OLMo 3, Qwen3-Coder 30B-A3B and Inkling-Small have gone, Inkling 2 and Qwen4 are new |
| 08:59 | `run.py prefetch` pinned the 12 deployments; `run.py dev init` | `model_pins.json`: 12 new pins, no earlier pin changed |
| 08:59 | `run_api_local.sh`, detached (`setsid`), two launchers: GLM-5.2, Inkling 2 Small and both Qwen3 235B with 3 cells at a time (`logs/local_driver_3.log`); the other eight with 2 (`local_driver_2.log`); fertility left for the end (`P4_NO_FERTILITY=1`) | preflight PASS (120 cells allowed per experiment) |
| 09:35 | Hy4-Flash, the slowest (17 of 162 Arm A cells in 35 minutes), stopped by its exact process ids and restarted alone with 3 cells at a time (`logs/local_driver_hy4flash.log`; its first log kept as `logs/local_task_2_first.log`) | no finished cell lost; it did not get faster: its deployment, not the client, sets its pace |
| 10:23 | MiMo-V2.6-Flash: one ladder cell (`blk` `d25s3`, chunk 0) failed with HTTP 503 `crash_guard`: a server of the deployment crashed while answering that exact request, leaving 1 of its 2 servers | retried after its ladder process ended (below) |
| 10:30 | Qwen4 35B-A3B: one ladder cell (`dom` `d75s3a`, chunk 0) refused by the scorer: "position 1 has no log-probability for its own token"; its ladder ended PARTIAL (exit 3) at 10:31 | retried alone 10:32–10:36 (`logs/local_task_11_retry_primary.log`): complete. A transient incomplete answer, not Muse Spark Open's systematic one: its other 39 ladder cells were complete |
| 10:55–11:03 | MiMo-V2.6-Flash's ladder ended PARTIAL (39 of 40); the failed cell retried alone (`logs/local_task_3_retry_primary.log`) | refused again by the same `crash_guard`: the gateway will not send that request to the deployment's remaining server. To retry once more at the end of the run |
| 16:56–17:01 | MiMo-V2.6-Flash's failed ladder cell retried a second time, alone (`logs/local_task_3_retry2_primary.log`), while Hy4-Flash scored Arm B | **answered**: the cell is complete (287 rows, from the same pinned deployment, `…tp8-67558d72`); MiMo-V2.6-Flash has all 222 cells, so it keeps its ladder result. Nothing of this run is left out |
| 09:46–15:48 | the models finished, in order: Llama 4 Scout 09:46, Qwen3 30B-A3B Instruct 09:57, Qwen3 30B-A3B Thinking 10:27, Inkling 2 Mini 10:52, Qwen4 35B-A3B 11:19, Qwen3 235B-A22B Thinking 11:22, GLM-5.2 12:08, Qwen3 235B-A22B Instruct 14:03, GLM-5.3-Flash 14:43, Inkling 2 Small 15:48 (MiMo-V2.6-Flash 11:39, but for the cell above) | 222 of 222 cells each |
| 14:39–14:45 and 16:55–17:09 | Hy4-Flash's deployment stopped answering for a few minutes, twice (every request in flight timed out together, `TimeoutError` after 150 s) | the client's retries carried them: answered at the 4th attempt both times; no cell failed |
| 16:56–17:05 | `tools/fertility_api.py --run dev-20261215a` (`logs/fertility_api.log`), beside Hy4-Flash's Arm B | `manifests/fertility.json`: 72 rows, 12 models, 6 distinct tokenizers |
| 17:28 → 2026-12-16 08:36 | the laptop's lid was closed and it went to sleep, with Hy4-Flash at 13 of 20 Arm B cells | the process resumed on waking; its in-flight requests timed out once and were retried; no cell lost |
| 2026-12-16 08:55 | Hy4-Flash's last Arm B cell | the run COMPLETE |
| 2026-12-16 08:56–10:31 | `bash phase4/scripts/finalize_paper_results.sh`, with idle sleep blocked (`logs/finalize_paper_results.log`): fertility kept from the run; merge and export (COMPLETE: 109,080 Arm A, 48,000 ladder and 9,360 Arm B rows; `validate` VALID); the re-scored sample, 09:23–10:31 (Inkling 2 Small's deployment was slow); figures and tables of all three served runs into [`../paper_final/`](../paper_final/README.md); the paper's numbers; the copies into the paper; the anonymity check | exit 0 |
| 2026-12-16 10:35–10:42 | the same script without the export and the re-test, three times (`logs/finalize_paper_results_2.log`): the LaTeX tables refitted to ACL's 11-pt type (Table 3 without its never-switched columns, which stay in Table F3; Table E1 without its Status column; Table F2 with narrower column gaps; local checkpoints named without "Instruct" in the appendix tables), and the size figure's caption | exit 0; the same numbers |
| 2026-12-16 | `merged/arm_a.jsonl` (141.8 MiB) stored gzipped as `arm_a.jsonl.gz` (7.8 MiB), with `LARGE_FILES.sha256` and `.gitignore`, as in the earlier runs | `restore_large_files.sh dev-20261215a` verifies it |

## The re-scored sample (`analysis_addenda/retest/`)

300 Arm A sites per model, re-scored on 2026-12-16 by the same pinned deployments: **3,058 of 3,600
margins identical to the bit, 33 sign changes.** Eight models are repeatable (296–300 of 300
identical, no sign change). The two **Qwen3 235B-A22B** deployments are not: Instruct 77 of 300
identical, 18 sign changes (6 of them within 0.1 nat of zero), largest change 1.80 nats; Thinking
66 of 300, 12 sign changes, largest 0.89. The Qwen3 30B-A3B pair is in between (Instruct 1 sign
change, Thinking 2). Flag them as Mistral Large 4 was flagged in `dev-20261210a` (37 sign changes,
largest 43.7 nats), though their changes are far smaller.

## What it adds

All three served runs, drawn together: [`../paper_final/`](../paper_final/README.md); explained in
[`explanations/phase4/api_models_results_explained/10_final_results_for_writing.md`](../../../explanations/phase4/writing/phase4_10_final_results_for_writing.md).
