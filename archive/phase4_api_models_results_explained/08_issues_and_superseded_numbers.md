# 08 — Issues found in this run, and superseded numbers

> What went wrong or was found wanting, what it changed, and which earlier statements no longer
> hold. Nothing here changes a Phase 3.3 number, but §6 reports a rounding fault, inherited from
> Phase 3.3's code, that moves some Kaplan–Meier medians of both phases; it is left for the author
> to decide.

---

## 1. Operational incidents (no effect on any number)

| incident | what happened | effect | fix |
|---|---|---|---|
| **The first launch stalled** (12:12–12:20) | 54 requests in flight, each on a new TLS connection; the laptop's path to the API dropped packets, and TCP waited up to 120 s between resends. 8 of 9 processes read nothing for minutes ([03 §7](03_code_and_pipeline.md#7-the-first-launch-and-why-it-stalled-12121220)) | none: finished cells are atomic files; 15 Arm A and 6 ladder cells were kept, and the rest redone | one reused connection per thread; a 150 s limit per request, then a retry on a fresh connection; 27 requests in flight ([03 §8](03_code_and_pipeline.md#8-the-fix-and-the-relaunch-122541)) |
| **A server error failed a cell** | the first client did not retry `HTTP 500`; one DeepSeek cell failed with "Internal server error" | none: the failure was recorded and the cell redone on resume | 500 is now retried with backoff, like 502–504 |
| **Killed jobs left "RUNNING" manifests** | the jobs stopped with SIGKILL in the first launch never wrote their end status | `job_provenance.csv` lists them as RUNNING; their finished cells are valid and verified by `validate` | — (kept as the honest record) |
| **DeepSeek and Arm B were slow** | DeepSeek scored 1 Arm A cell per minute with two cells side by side, against 1.6–8 for the others with one; Arm B made one generation at a time per cell | none | DeepSeek ran two cells at a time in Arm A and three in the ladder; the Arm B of Qwen3.5 122B, Qwen3.5 397B and DeepSeek ran four ([03 §9](03_code_and_pipeline.md#9-the-slow-ones-deepseek-and-arm-b)) |
| **The first probe hung** (2026-10-22) | four deployments did not answer; each request waited 360 s, four times | none (stopped, nothing written) | probe requests wait 60 s, twice; a model that does not answer is recorded and skipped |
| **Gateway error texts named its internals** | a 500 answer quoted an internal route name | it would have gone into the public repository with the probe's record | errors are cut to their first sentence (`_err` in `tools/voyager_models.py`) |

**Retries over the run** (the logs, from the relaunch on): 1,294 retries of 1,156 requests
(1,100 `RemoteDisconnected`, 147 `HTTP 503`, 46 `HTTP 500`, 1 timeout), 1,167 of them
DeepSeek-V4.1-Flash's. Every retried request succeeded by its fourth attempt of the eight
allowed ([03 §8](03_code_and_pipeline.md#8-the-fix-and-the-relaunch-122541)).

---

## 2. Measurement findings (not bugs: they are reported)

| finding | evidence | consequence |
|---|---|---|
| **Rounded scores** | the probe: 33 of 36 models' margins on a 1/8–1/32 nat grid; the run: 778 exact ties in 81,810 margins (Table A1) | a tie is not counted as reversion; margins near zero are uncertain |
| **Batching noise** | the same request gave a different log-probability (0.04 nat at one site); the re-scored sample: 2,061 of 2,700 margins identical to the bit, 39 changed sign (Table A2) | single margins near zero are not reliable; rates moved by at most 1.3 points on the samples |
| **Two deployments vary far more** | Gemma 4: median change 0.11 nat, largest 10.7, 14 sign changes at margins of 0.25–4.6 nats; Qwen3.5 122B: 273 of 300 margins changed, 20 sign changes. Same pinned deployment throughout | for these two, single margins are not reliable even far from zero; Gemma 4's rule-effect intervals are the widest of any model. The cause is on the server and not visible to us |
| **OLMo 3 ends its turn in Arm B** | first generated token `<\|im_end\|>` (7B: log-probability −0.34; 32B Instruct: −0.09); 290 (7B) and 334 (32B Instruct) of 780 generations empty; Phase 3.3: 0 of 7,800 | OLMo 3's Arm B measures "stops at once", not reversion; Arm A unaffected |
| **Qwen3.5 397B also ends its turn, sometimes** | 48 of 780 generations empty, 28 of them in `blk` × `d50s3`. Two of them asked again after the run, with special tokens kept: the only token generated was `<\|im_end\|>` (log-probability −0.46 and −0.70, against −1.08 and −0.83 for `" $"`); the same deployment answered | its reach is lowered by those 48; Arm A unaffected |
| **Quantized weights** | the listing: Qwen3.5 fp8, DeepSeek mxfp4 | the served model is the quantized one (Table 1) |
| **Job manifests describe the laptop** | every job manifest records `dtype: bfloat16`, `lm_head_fp32: true` and the laptop's GPU | these are the config's local settings, unused by served models; the rows' `dtype` (served precision) and `fp32_head: false`, and `model_pins.json`, record what was measured ([03 §13](03_code_and_pipeline.md#13-merge-export-and-validate)) |

---

## 3. Fixed in the code during this work

| what | before | after |
|---|---|---|
| **Arm B and H5 row labels** | `"p33/1"` written as a literal, whatever the run | the pipeline's label, `p4/1` (a test checks every experiment's rows) |
| **Slurm job names** | `p33-<job>` | `p4-<job>` |
| **H5 for a model with no base twin** | its "targeted" arm would have been the first roles in alphabetical order (no base risk to rank them by) | an instruct model without a base twin is not an H5 model; every served model is left out |
| **The plain-language report** | one verdict whatever the numbers; on this run it would have read "in **18 of 90** the interval includes zero — handing over the glossary barely changes what gets written" | the counts, and no verdict: "Its interval lies above zero (the table helps) in **72 of 90**, below zero in 0, and includes zero in 18. Helping is not the same as being enough" (a test checks the counts) |

---

## 4. Superseded statements

| earlier | now |
|---|---|
| "Every model gave the same margins twice, bit for bit" (the probe, 2026-10-22) | true for short requests sent one at a time to a quiet server; **under load the same request can return a different log-probability** ([01 §5](01_theory.md#5-batching-noise-the-same-request-a-different-answer)) |
| "About 0.9 s per pair, so roughly 4 hours per model" (one model at 200 tokens) | measured: Arm A took 19.9 minutes (OLMo 3 7B Instruct) to 160.5 (DeepSeek-V4.1-Flash, two cells at a time); a whole model 45 minutes to 5 h 43 min, nine models side by side ([03 §9](03_code_and_pipeline.md#9-the-slow-ones-deepseek-and-arm-b)) |
| "36 models serve both arms" | still true of the protocol; but OLMo 3 Instruct mostly, and Qwen3.5 397B sometimes, return empty text under it (§2) |
| `share_on_1_32_grid` as a test of rounding | a margin is computed from two requests; batching moves it off the grid, so the run's grid share is lower than the probe's (Table A1) |

---

## 5. What is *not* an issue (checked)

- **The materials.** The plan of `dev-20261023a` has the same 3,030 sites as Phase 3.3's held-out
  run; the figure script refuses otherwise.
- **The key.** It is in no file of the repository or of the results (searched for the key's text).
- **Concurrency.** Two cells side by side give the same rows as one at a time (a test).
- **The pins.** Every answer was checked against its deployment's pin; 0 cells failed with
  `ServedModelChanged`, and the re-test's 2,700 answers came from the pinned deployments too.
- **Phase 3.3's numbers.** Unchanged: the comparison tool still reproduces its 36 + 19 tables.

---

## 6. Found, not fixed: a rounding fault in the Kaplan-Meier median

> **Update 2026-12-10: fixed by deviation D14.** The code now computes S exactly; the six served medians below are corrected in `phase4/results/dev-20261023a/analysis_addenda/km_median_d14/` (reproduced exactly from the export first), and Phase 3.3's 14 in its own addendum. See [`../december_2026_fixes_and_frontier_run.md`](../../explanations/phase4/december_2026_fixes_and_frontier_run.md).

| | |
|---|---|
| **What** | `kaplan_meier` ([`p4/analysis/kstar.py`](../../phase4/code/p4/analysis/kstar.py) 124–149, a copy of Phase 3.3's frozen code) takes as the median the first event at which the survival curve S ≤ 0.5, and computes S as a product of floating-point factors. When S is exactly 1/2 at an event, the product can come out as 0.5000000000000001, and the median moves to the next event. |
| **Evidence** | OLMo 3 7B Instruct, `dom`: S = 45/90 = 1/2 exactly at the 45th switch (`k*` = 7.27); the code gets 0.5000000000000001 and reports 9.44 ([02 §3](02_mathematics_and_statistics.md#3-kaplanmeier-for-one-model-olmo-3-7b-instruct-dom)). Recomputed in exact fractions from the exported site rows: 8 of the 18 served model × grammar groups reach S = 1/2 exactly, and 6 of their medians move, by 0.03 to 2.16 examples. In Phase 3.3's held-out run, 21 of 42 groups reach it and 14 medians move, by 0.02 to 1.56 examples (the largest: Llama-3.2 1B, `blk`, 6.86 against 5.30). |
| **Effect** | the point medians of Table 4 and Figure 4 only; rates, effects, reach and the other numbers are untouched. The bootstrap intervals call the same function, so some of their replicates carry the same rounding. |
| **Why not fixed here** | Phase 3.3's medians are registered results of frozen code: correcting them is a dated deviation, and a decision for the author. Phase 4's copy should change with it, or the two phases' medians stop being comparable. A fix is one line: compare with a tolerance (`s <= 0.5 + 1e-12`), or compute S in exact fractions. |

The six served medians that move, as exported → in exact arithmetic: OLMo 3 7B Instruct `dom`
9.44 → 7.27 and `blk` 12.09 → 12.06; Qwen3-Coder `blk` 5.91 → 5.06; DeepSeek-V4.1-Flash `blk`
5.93 → 5.43; Qwen3.5 122B `blk` 5.98 → 5.75; Gemma 4 `blk` 2.70 → 2.58.

---

## 7. The frontier run, `dev-20261210a` (added 2026-12-10)

The second served run (ten frontier models; results in [09](09_frontier_run_results.md)). Its
incidents, what they changed, and the code changed to finish it.

### 7.1 Incidents

| incident | what happened | effect | what was done |
|---|---|---|---|
| a mistaken `kill` | at 09:43 a `pgrep -f` pattern matched the shell that ran it; the driver and every model process ended | none on any number: finished cells are atomic, unfinished ones were redone | relaunched at 12:09, detached (`setsid`), with `P4_ARRAY`; the relaunch overwrote ten models' first-launch logs |
| GLM-5.3 does not answer | 150-second timeouts, request after request: 2 of 162 Arm A cells in 2 h 49 min | the model is not in any result | stopped at 12:07; `--exclude asu-rc/glm-5-3` everywhere |
| Muse Spark Open's ladder refused | its deployment returns no log-probabilities for every full block of 1,024 prompt tokens ([09 §10](09_frontier_run_results.md#10-the-two-deployments-that-could-not-be-used-in-full)) | 10 ladder cells failed; Arm A and Arm B complete | left out of the ladder results only (`--exclude-ladder`), with the reason in the captions |
| the export crashed | `plots.margin_distributions` divided by zero for GLM-5.3, whose 2 cells leave some conditions empty | none on any number (the export's CSVs were written first) | the plot skips empty groups (`p4/reporting/plots.py`) |

### 7.2 Findings (reported, not bugs)

- **Five frontier models mostly write reasoning, not a program, in Arm B** (gpt-oss-120b 100% of
  outputs unparseable, Hy4 96%, Inkling-Small 88%, MiniMax-M3 85%, Mistral Large 4 71%). For them,
  reach measures whether a program is written at all ([09 §7](09_frontier_run_results.md#7-free-generation-arm-b-five-models-write-reasoning-not-a-program)).
- **gpt-oss-120b barely responds to the table or to worked examples** (rule effect `dom` +0.168
  [−0.002, +0.358] nats; Kaplan–Meier median not reached within 32 examples). It is used, like every
  model, from raw text with no chat template.
- **Four deployments return unrounded log-probabilities** (Hy4, Mistral Large 4, Muse Spark Open,
  Beam-1.0): no bf16 grid, and Hy4 has no ties at all.
- **Mistral Large 4's deployment is not repeatable.** Re-scored, 69 of 300 margins changed, by up
  to 43.7 nats, and 37 (12.3%) changed sign; 10.9% of its run margins exceed 10 nats in size, where
  no other frontier model has more than 1.5%. Its numbers are unreliable. It is kept and flagged
  (as Gemma 4 and Qwen3.5 122B-A10B were in October); leaving it out is the author's decision
  ([09 §8](09_frontier_run_results.md#8-precision-rounding-ties-and-re-scoring)).

### 7.3 Code added or changed to finish the run (none of it scoring code)

| file | change |
|---|---|
| `tools/fertility_api.py` (new) | fertility for a run's served models, side by side, leaving out a model that does not answer; the same rows as `run.py <stage> fertility` (tested: `tests/test_fertility_api.py`) |
| `tools/paper_figures_api.py` | `--exclude-ladder` and its reason; the re-test figure's axis reaches every model's largest change (Mistral Large 4's 43.7 nats fell off it); refuses any other served model whose ladder misses a site at a rung; Mistral Large drawn in its own colour (it shared OLMo 3 Think's marker); Figure 4's caption no longer mentions the Kaplan–Meier rounding fault, which D14 corrected |
| `p4/reporting/plots.py` | `margin_distributions` skips a model × condition with no rows |
| `scripts/finalize_served_results.sh` | fertility first; the ladder exclusion; `SKIP_EXPORT=1` reuses a current export |
| `scripts/paper_numbers.py` | `\ServedSizeRange` writes about 1T as `1T`; `\NumServedLabs` renamed `\NumServedFamilies` (it counts model families, and some labs have two) |

### 7.4 Superseded statements

| earlier | now |
|---|---|
| "nine served models" (this folder, the paper's served-model section) | **nineteen**: nine on 2026-10-23, ten on 2026-12-10 (GLM-5.3 left out) |
| served models span "7B to about 550B" | **7B to about 1T** (Mistral Large 4, MiMo-V2.6-Pro) |
| the rule effect's interval is above zero in "17 of 18" served groups | **35 of 38** (all nineteen) |
| served Kaplan–Meier medians "`dom` 1.7–9.4, `blk` 1.9–15.3" ([00 §2](00_complete_results.md#2-the-answers-in-one-table)) | October nine, exact (D14): `dom` 1.68–7.27, `blk` 1.89–15.33; all seventeen measured: `dom` 1.10–8.00, `blk` 1.89–15.33, and gpt-oss-120b not reached |
| fertility "not computed" for `dev-20261210a` (its README while it ran) | computed after the run, without GLM-5.3 ([09 §9](09_frontier_run_results.md#9-fertility-the-respelling-does-not-lengthen-the-text)) |

---

## 8. The third run, `dev-20261215a`, and the redrawn figures (added 2026-12-16)

The third served run (twelve models: two sizes from one lab, Qwen3's instruct and thinking
versions, Qwen4), and the figures and tables redrawn for the paper. Results: [10](../../explanations/phase4/writing/phase4_10_final_results_for_writing.md).

### 8.1 Incidents

| incident | what happened | effect | what was done |
|---|---|---|---|
| Hy4-Flash slow | its deployment answered about 31 Arm A cells an hour all day, at 2 or 3 cells at a time alike | it finished last | restarted alone at 09:35 by its exact process ids, 3 cells at a time; no cell lost |
| Qwen4 ladder cell refused | an answer with a missing log-probability (`position 1 has no log-probability for its own token`), once | that cell only | retried alone, complete: transient, not Muse Spark Open's systematic fault |
| MiMo-V2.6-Flash ladder cell refused | a server of its deployment crashed while answering one request; the service's crash guard then refused the same request while the model was down to 1 of its 2 servers (10:23, again 10:55–11:03) | 39 of 40 ladder cells until 17:00 | retried once more at 16:56: answered by the same pinned deployment; nothing left out |
| Hy4-Flash stalls | its deployment stopped answering for a few minutes, twice (14:39–14:45, 16:55–17:09): every request in flight timed out together | none: the fourth attempt was answered each time | the client's retries |
| the laptop slept | its lid was closed at 17:28 with Hy4-Flash at 13 of 20 Arm B cells; it woke at 08:36 | none: the process resumed, its in-flight requests were retried | the finishing script ran with idle sleep blocked (`systemd-inhibit`); a closed lid still suspends the laptop |

### 8.2 Findings (reported, not bugs)

- **The two Qwen3 235B-A22B deployments are not repeatable to the bit**: re-scored, 77 and 66 of
  300 margins identical, 18 and 12 sign changes, largest change 1.80 and 0.89 nats. Flagged like
  Mistral Large 4, though far smaller ([10 §8](../../explanations/phase4/writing/phase4_10_final_results_for_writing.md#8-precision-and-repeatability-table-g1)).
- **Hy4-Flash writes reasoning, not a program, in Arm B** (779 of 780 outputs), like Hy4.
- **Three of 28 pair intervals exclude zero** (Table 5): Inkling 2 Mini → Small in both grammars
  (size and precision change together), and Qwen3 235B-A22B instruct → thinking in `dom`
  ([10 §5](../../explanations/phase4/writing/phase4_10_final_results_for_writing.md#5-two-sizes-of-one-lab-and-thinking-against-instruct-table-5)).

### 8.3 Code added or changed (none of it scoring code)

| file | change |
|---|---|
| `p4/governance/registry.py`, `splits.py` | the twelve models registered as development models (before the run; the run's source hashes include them) |
| `configs/dev_api_pairs.json` (new) | the frontier run's config with only the models and note changed |
| `tools/paper_figures_api.py` | **redesigned**: four figures at the printed ACL size (two colour groups, no per-model labels: `fig_scale`, `fig_table_effect`, `fig_examples`, `fig_generation`) and ten LaTeX tables (Tables 1, 2, 3, 5, E1, F1–F4, G1); the within-lab pairs with paired intervals (`T7_pairs`); one reason per model left out of the ladder; table widths fitted to ACL's 11-pt type |
| `scripts/finalize_paper_results.sh` (new) | finishes the third run and draws all three runs into `phase4/results/paper_final/`; replaces `finalize_served_results.sh`, kept as the record of 2026-12-10 |

### 8.4 Superseded statements

| earlier | now |
|---|---|
| "nineteen served models" ([09](09_frontier_run_results.md), the paper's comments) | **31**: nine on 2026-10-23, ten on 2026-12-10, twelve on 2026-12-15 |
| the paper's served-model figures are in `phase4/results/paper_figures_served/` | **`phase4/results/paper_final/`**; `paper_figures_served/` is the record of 2026-12-10 |
| figure names `fig2_reversion`, `fig3_scale`, `fig4_adaptation`, `fig5_generation`, `figA5_precision`, `figA6_retest` (the paper) | `fig_table_effect`, `fig_scale`, `fig_examples`, `fig_generation`, and Table G1 ([10 §10](../../explanations/phase4/writing/phase4_10_final_results_for_writing.md#10-the-figures-and-tables-redrawn-2026-12-1516)) |
| the rule effect's interval is above zero in "35 of 38" served groups; range +0.17 to +1.01 nats | **59 of 62**; +0.17 to +1.35 |
| served reversion with the table 40–51% | **40–52%** |
| Table 3 has the share never switched | medians only (it is one column wide); the share never switched is in Table F3 |
