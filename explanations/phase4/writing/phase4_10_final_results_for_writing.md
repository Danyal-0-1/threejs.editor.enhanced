# 10 — The final results: all 31 served models, for writing the paper

> **Runs:** the third served run, `dev-20261215a` (twelve models, in
> [`phase4/results/dev-20261215a/`](../../../phase4/results/dev-20261215a/README.md)), drawn with
> the October run (`dev-20261023a`, nine models) and the frontier run (`dev-20261210a`, ten), beside
> Phase 3.3's ten instruct models.
>
> **Dates:** scored 2026-12-15 08:59 MST → 2026-12-16 08:55. The laptop slept from 17:28 to 08:36
> (its lid was closed); the last model, Hy4-Flash, resumed by itself and lost nothing. Finished
> and drawn 2026-12-16 (`phase4/scripts/finalize_paper_results.sh`).
>
> **Status:**
>
> - **The third run is complete:** 12 models × 222 cells, nothing missing, failed or left out;
>   `validate` VALID.
> - **The results the paper is written from are in
>   [`phase4/results/paper_final/`](../../../phase4/results/paper_final/README.md).** The paper's
>   figures, tables and `preamble/numbers.tex` were copied or generated from there.
> - Left out, as on 2026-12-10: GLM-5.3 (every result; its deployment did not answer) and Muse
>   Spark Open's ladder (its deployment drops log-probabilities past 1,024 tokens: [09 §10](../../../archive/phase4_api_models_results_explained/09_frontier_run_results.md#10-the-two-deployments-that-could-not-be-used-in-full)).
>
> **How to read it:**
>
> - **Every served-model number is a development result: exploratory.**
>   `phase4/PREREGISTRATION.md` is still a draft ([01 §1](../../../archive/phase4_api_models_results_explained/01_theory.md#1-development-evidence)).
> - **Phase 3.3's numbers beside them are its registered held-out results**, on the same cells.
> - This file reads the three served runs together. Each run in detail: [00](../../../archive/phase4_api_models_results_explained/00_complete_results.md)
>   (October), [09](../../../archive/phase4_api_models_results_explained/09_frontier_run_results.md) (frontier), and the third run's
>   [`README.md`](../../../phase4/results/dev-20261215a/README.md).

**Where each result goes in the paper.** Every file is in `phase4/results/paper_final/`; the
captions are drafted in its `CAPTIONS.md`, and every check the script made is in `PROVENANCE.md`.

| in the paper | file | shows | here |
|---|---|---|---|
| Table 1 (§4, one column) | `tables/tab1_models.tex` | the model groups | §1 |
| Figure `fig:reversion` (one column) | `fig_table_effect.pdf` | reversion without the table, with a length-matched filler, with the table | §3 |
| Table 2 (§5, `table*`) | `tables/tab2_h4.tex` | H4, Phase 3.3 (confirmatory; unchanged) | – |
| Figure `fig:scale` (`figure*`) | `fig_scale.pdf` | reversion against total parameters, 0.5B to about 1T | §4 |
| Table 5 (§5, `table*`) | `tables/tab5_pairs.tex` | two sizes of one lab; instruct and thinking of the same weights | §5 |
| Figure `fig:adaptation` (one column) | `fig_examples.pdf` | reversion as worked examples are added | §6 |
| Table 3 (§5, one column) | `tables/tab3_adaptation.tex` | Kaplan–Meier medians, Phase 3.3 (the registered endpoint) | §6 |
| Figure `fig:generation` (one column) | `fig_generation.pdf` | free generation: sites reached, familiar spelling there | §7 |
| Tables F1–F4 (Appendix F) | `tables/tabF1_reversion.tex` … `tabF4_generation.tex` | every model's numbers behind the four figures | §3–7 |
| Table G1 (Appendix G) | `tables/tabG1_served_checks.tex` | precision, ties, the re-scored sample | §8 |
| Table E1 (Appendix E, a page of its own) | `tables/tabE1_all_models.tex` | every model scored | §1 |
| numbers in the text | `papers/acl2027/preamble/numbers.tex` | 51 commands, generated | §10 |

Table 4 (H5, repair) is filled by hand, and `fig1_overview` is the author's to draw.

---

## 1. What ran in the third run

**Why these twelve: comparisons, not more rows.** The frontier run took the largest model of each
lab. This run adds the smaller model of the same labs, and the thinking version of the same
weights, so that size and reasoning can be compared **within one lab** (§5). Chosen from the
service's list and probe of 2026-12-15 ([`phase4/code/configs/voyager/`](../../../phase4/code/configs/voyager/)).

| model | total | active | served as | compared with |
|---|---:|---:|---|---|
| Inkling 2 Mini | 26B | 3.4B | bf16 | Inkling 2 Small (a lab new to the service) |
| Qwen3 30B-A3B Instruct | 30B | 3B | – | Qwen3 235B-A22B Instruct; its own thinking version |
| Qwen3 30B-A3B Thinking | 30B | 3B | – | Qwen3 235B-A22B Thinking |
| Qwen4 35B-A3B | 35B | 3B | bf16 | – (the newest Qwen) |
| Llama 4 Scout | 109B | 17B | bf16 | Llama 4 Maverick, 400B (frontier run) |
| Hy4-Flash | 220B | 12B | fp8 | Hy4, 770B (frontier run) |
| Qwen3 235B-A22B Instruct | 235B | 22B | – | its own thinking version |
| Qwen3 235B-A22B Thinking | 235B | 22B | – | |
| MiMo-V2.6-Flash | 309B | 15B | mxfp4 | MiMo-V2.6-Pro, about 1T (frontier run) |
| GLM-5.3-Flash | 320B | 18B | fp8 | GLM-5.2 |
| Inkling 2 Small | 594B | 17B | nvfp4 | |
| GLM-5.2 | about 740B | – | mxfp4 | (GLM-5.3, the larger model of 5.3's generation, did not answer) |

**Cells:** exactly those of Phase 3.3's held-out run and of the two earlier served runs: both
grammars × the five held-out lexicons, every site (1,515 per grammar); config
`phase4/code/configs/dev_api_pairs.json` (hash `4da082c57a39`), the frontier run's settings and
seeds with only the model list changed.

| experiment | rows (twelve models) | cells |
|---|---:|---:|
| Arm A | 109,080 | 1,944 |
| ladder (primary) | 48,000 | 480 |
| Arm B | 9,360 generations | 240 |
| fertility | 72 | – (6 tokenizers × 2 grammars × 6 lexicons) |

**Measurement health:**

- **Every answer came from its model's pinned deployment** (0 cells refused with
  `ServedModelChanged`; `phase4/results/model_pins.json` gained 12 pins and changed none).
- **About 3,580 retries**, almost all after a dropped connection (`RemoteDisconnected`: 3,532);
  the others were 22 timeouts (Hy4-Flash's deployment stopped answering for a few minutes, twice),
  a few HTTP 5xx answers (most of them MiMo-V2.6-Flash's refusals, below) and 5 SSL errors.
  3,552 requests needed a second attempt, 10 a third, 7 a fourth; 3 used all eight (the MiMo cell
  below).
- **Two cells failed and were retried until complete:** a Qwen4 ladder cell (the scorer refused an
  answer with a missing log-probability; complete on its first retry) and a MiMo-V2.6-Flash ladder
  cell (a server of that deployment crashed while answering it, and the service's crash guard
  refused the same request twice; it was answered at 17:00, by the same pinned deployment).
- **1,510 of the 109,080 Arm A margins are exact ties (1.38%)** (§8).

**Time:** Llama 4 Scout finished at 09:46, Qwen3 30B-A3B Instruct 09:57, Qwen3 30B-A3B Thinking
10:27, Inkling 2 Mini 10:52, Qwen4 11:19, Qwen3 235B-A22B Thinking 11:22, GLM-5.2 12:08, Qwen3
235B-A22B Instruct 14:03, GLM-5.3-Flash 14:43, Inkling 2 Small 15:48, MiMo-V2.6-Flash 17:00 (its
one refused cell) and Hy4-Flash 08:55 the next morning. Hy4-Flash's deployment set the pace all
day (about 31 Arm A cells an hour, whatever else was running).

---

## 2. The answers in one table

| question | the third run (12 models) | all 31 served models | Phase 3.3's 10 instruct models |
|---|---|---|---|
| **Do they revert, with the table?** | **Yes, all twelve.** `dom` 42.5–51.4%, `blk` 42.2–51.9% | `dom` 39.8–51.4%, `blk` 41.0–51.9% | `dom` 40.0–52.3%, `blk` 43.6–52.9% |
| **Does the table help?** | **Yes, in all twelve, not enough.** Reversion falls by 3.0–16.4 points (`dom`) and 3.3–16.1 (`blk`); mean change in M +0.20 to +1.06 nats (`dom`), +0.28 to +1.35 (`blk`), interval above zero in 24 of 24 | lowers reversion in 31 of 31 models, in both grammars; median drop 6.9 points (`dom`), 7.9 (`blk`); +0.17 to +1.35 nats, 59 of 62 above zero | 9 of 10 (`dom`), 10 of 10 (`blk`); median drop 4.4 / 6.1 points; +0.16 to +0.60 nats, 19 of 20 |
| **Does a filler of the same length help?** | – | **No:** median change −0.2 points against no table | No: +0.5 / +0.4 points |
| **Does size help?** | Within one lab, 1 of the 7 new size pairs changes in both grammars (Inkling 2 Mini → Small, −8 points); the others do not (§5) | no trend from 7B to about 1T; 1 of 11 size pairs | no trend, 0.5–72B (D11) |
| **Thinking instead of instruct, same weights** | Qwen3: more reversion, +1.2 / +2.8 points (30B) and +5.1 / +2.0 (235B); one interval excludes zero (235B, `dom`) | with OLMo 3 32B (+1.4 / +3.1): 6 of 6 point estimates positive, 1 of 6 intervals excludes zero | – |
| **Worked examples** (Kaplan–Meier median) | all twelve reach a median: `dom` 1.6–5.8, `blk` 3.3–9.8 examples | `dom` 1.1–8.0, `blk` 1.9–15.3; gpt-oss-120b reaches none within 32; Muse not measured | `dom` 1.5–4.5, `blk` 3.2–11.2 |
| **Never switched within 32 examples** | 156 of 1,097 (14%) `dom`, 211 of 1,183 (18%) `blk` | 457 of 2,657 (17%), 598 of 2,899 (21%) | 158 of 979 (16%), 217 of 1,016 (21%) |
| **Free generation (Arm B)** | Hy4-Flash writes reasoning, not a program (779 of 780 outputs); the other eleven reach 11–64% of sites and write the familiar spelling at 2.5–35% of those | reach 25.1%; familiar at 12.0% of the sites reached | reach 13.5%; familiar at 19.8% |
| **Precision** | 1,510 ties in 109,080 margins (1.38%); Hy4-Flash and both Inkling 2 return unrounded scores | 3,193 in 281,790 (1.13%) | 0 ties (fp32 output layer) |
| **Repeatability (300 sites re-scored per model)** | 3,058 of 3,600 margins identical; 33 changed sign, 30 of them the two Qwen3 235B-A22B deployments' (§8) | 7,609 of 9,300; 133 | – |

The ranges are per model and grammar (Tables F1–F4). Kaplan–Meier medians are D14's exact ones
for every run ([08 §6](../../../archive/phase4_api_models_results_explained/08_issues_and_superseded_numbers.md)).

---

## 3. Reversion and the token table

**Figure:** `fig_table_effect` (one column). **Tables:** F1 (reversion, every model), F2 (the
registered metric, the mean change in the margin M).

- **The table lowers reversion in 40 of 41 models for `dom` and in all 41 for `blk`**, but only a
  little: the median model drops by 6.3 points (`dom`) and 7.2 (`blk`). The one exception is a
  Phase 3.3 checkpoint in `dom` (−1.5 points). Every served model drops, by 0.8–16.4 points
  (`dom`) and 3.0–16.1 (`blk`).
- **A filler of the same length does not lower it** (served median −0.2 points; Phase 3.3 +0.5 and
  +0.4), so the drop comes from what the table says, not from a longer prompt.
- **In the registered metric** the table's effect is +0.16 to +1.35 nats over all 41 models, with
  an interval above zero in 78 of 82 model × grammar groups.
- **With the table, 40–53% of sites still revert** in every model, local or served.

The slopegraph shows this without a label: thin lines one per model (41), thick lines the median
model of each group. Every model's number is in Table F1.

---

## 4. Size: no help from 0.5B to about 1T

**Figure:** `fig_scale` (`figure*`, text width).

- **Reversion with the table stays at 40–53%** across 0.5B to about 1T total parameters: local
  `dom` 40–52%, `blk` 44–53%; served `dom` 40–51%, `blk` 41–52%. The largest served models revert
  as often as Phase 3.3's 0.5B checkpoint.
- **Grey lines join the sizes of one family** (11 families, one post-training variant each). They
  go up as often as down; §5 tests them pair by pair.
- **Mixtures of experts are plotted at their total parameters.** Their active parameters (3B to
  52B) are in Table E1; on active parameters the picture is the same (no model is outside 40–53%).
- **This is an association.** Sizes were not assigned at random, and the served models also differ
  in precision and serving (Appendix G, §8).

---

## 5. Two sizes of one lab, and thinking against instruct (Table 5)

**The third run's purpose.** Each row is the change in reversion with the table, second model
minus first, in percentage points, with a **paired** 95% template-cluster bootstrap interval (the
same resample for both models, B = 2000; `tables/T7_pairs.csv`). * = the interval excludes zero.

| family | change | `dom` | `blk` | models from |
|---|---|---|---|---|
| Qwen2.5-Coder | 0.5B → 32B | −4.5 [−10.3, +1.1] | +1.3 [−4.9, +7.4] | Phase 3.3 |
| DeepSeek-Coder | 1.3B → 33B | +2.5 [−1.6, +6.6] | −2.3 [−7.3, +2.5] | Phase 3.3 |
| OLMo 3 Instruct | 7B → 32B | −0.2 [−5.0, +4.8] | −0.9 [−5.6, +4.3] | October |
| Qwen3.5 | 27B → 397B | +2.0 [−2.6, +6.5] | +1.3 [−4.1, +6.2] | October |
| Qwen3 Instruct | 30B → 235B | −3.7 [−8.3, +0.1] | +0.5 [−3.3, +4.1] | third |
| Qwen3 Thinking | 30B → 235B | +0.2 [−4.3, +4.9] | −0.3 [−4.5, +3.7] | third |
| **Inkling 2** | 26B → 594B | **−7.8 [−11.8, −3.8]\*** | **−8.6 [−12.8, −4.2]\*** | third |
| Llama 4 | 109B → 400B | −5.6 [−11.6, +0.6] | +1.5 [−3.3, +6.4] | third, frontier |
| Hy4 | 220B → 770B | −0.6 [−4.9, +3.6] | +1.8 [−3.1, +6.5] | third, frontier |
| MiMo-V2.6 | 309B → about 1T | −0.5 [−4.4, +3.4] | −3.2 [−6.7, +0.5] | third, frontier |
| GLM (5.3-Flash vs 5.2) | 320B → 740B | +2.1 [−1.6, +5.9] | +0.4 [−2.8, +3.6] | third |
| OLMo 3 32B | instruct → thinking | +1.4 [−1.2, +4.0] | +3.1 [−0.5, +6.7] | October |
| Qwen3 30B-A3B | instruct → thinking | +1.2 [−3.1, +5.2] | +2.8 [−0.2, +5.7] | third |
| **Qwen3 235B-A22B** | instruct → thinking | **+5.1 [+2.0, +8.3]\*** | +2.0 [−1.7, +5.5] | third |

**What it shows:**

- **Size within one lab does not lower reversion, with one exception.** Of 22 size-pair ×
  grammar changes, 2 have an interval that excludes zero, both Inkling 2's: the 594B model reverts
  about 8 points less than the 26B one, in both grammars. The other ten pairs, from 0.5B → 32B to
  309B → about 1T, show no change; the largest point estimates (Llama 4 `dom` −5.6, Qwen2.5-Coder
  `dom` −4.5, Qwen3 Instruct `dom` −3.7) have intervals that include zero and are not matched in
  `blk`.
- **Inkling 2's two models also differ in precision:** Mini is served in bf16, Small in nvfp4. Size
  and precision change together, so this pair cannot separate them.
- **The thinking version reverts slightly more, never less:** all six point estimates are
  positive (+1.2 to +5.1 points). One interval excludes zero (Qwen3 235B-A22B, `dom`).
- **Qwen3 235B-A22B's deployments are the least repeatable of the run** (§8: 18 and 12 sign
  changes in 300). Those changes go both ways and would move a model's rate by well under one
  point, so they do not explain +5.1 points; still, they are the deployments to name if a reviewer
  asks.
- **Many comparisons, no correction:** 28 intervals at 95% would give about 1.4 that exclude zero
  by chance alone, if nothing changed. Three do. Inkling 2's holds in both grammars; the thinking
  one in one grammar only.
- **GLM's pair is not a clean size pair.** GLM-5.3-Flash is a newer generation than GLM-5.2; the
  larger GLM-5.3 did not answer the probe.

**Free generation, pair by pair (descriptive, no test).** At the sites a model reaches in Arm B,
the larger model of a served pair writes the familiar spelling less often in 7 of the 8 pairs
that can be compared, in both grammars (Qwen3.5: in `dom` only; Hy4-Flash reaches no site):

| pair | `dom`: familiar at the sites reached | `blk` |
|---|---|---|
| GLM-5.3-Flash → GLM-5.2 | 12.4% → 2.5% | 10.9% → 6.0% |
| Qwen3 30B → 235B Instruct | 21.2% → 9.7% | 20.8% → 11.9% |
| Qwen3 30B → 235B Thinking | 21.0% → 16.0% | 23.7% → 14.1% |
| Inkling 2 Mini → Small | 10.2% → 5.9% | 12.3% → 9.2% |
| Llama 4 Scout → Maverick | 24.2% → 19.4% | 35.1% → 20.8% |
| MiMo-V2.6-Flash → Pro | 8.0% → 5.2% | 9.1% → 7.1% |
| OLMo 3 7B → 32B Instruct | 40.7% → 30.3% | 71.4% (14 sites) → 32.1% |
| Qwen3.5 27B → 397B | 17.5% → 14.0% | 11.4% → 15.8% |

The local pairs (Qwen2.5-Coder 0.5B → 32B, DeepSeek-Coder 1.3B → 33B) go down in `dom` and up in
`blk`. **Do not read this as a size effect yet:** the larger model also reaches more sites (for
example GLM: 34% → 64% in `dom`), so the two rates are computed on different sites. The test that
would settle it, the same comparison on the sites both models reach, with a paired interval, has
not been run. If it holds, it would say that size changes what a model writes more than what it
scores.

---

## 6. Worked examples

**Figure:** `fig_examples` (one column). **Tables:** 3 (Phase 3.3, the registered endpoint, main
text) and F3 (all models).

- **Worked examples lower reversion steadily, and 32 do not remove it.** The median model of all 40
  (Muse not measured) goes from 46% with no example to 22% with 32 (`dom`), and from 49% to 25%
  (`blk`), on the same 400 sites per model.
- **Kaplan–Meier median examples until a site first switches:** local `dom` 1.5–4.5, `blk`
  3.2–11.2; served `dom` 1.1–8.0, `blk` 1.9–15.3. The third run's twelve all reach a median
  (`dom` 1.6–5.8, `blk` 3.3–9.8). gpt-oss-120b (frontier run) reaches none within 32 in either
  grammar.
- **17% (`dom`) and 21% (`blk`) of the served models' initially wrong sites never switch** within
  32 examples (457 of 2,657 and 598 of 2,899); Phase 3.3: 16% and 21%.
- **Table 3 changed shape (2026-12-16):** it is one column wide, so it now holds the medians
  with their intervals only; the share never switched is in Table F3.

---

## 7. Free generation (Arm B)

**Figure:** `fig_generation` (one column). **Table:** F4.

- **Served models reach more decision sites and write the familiar spelling there less often**
  than the local checkpoints: reach 25.1% (23,577 of 93,930 sites) against 13.5%; familiar at the
  sites reached 12.0% (2,819 of 23,577) against 19.8%.
- **Hy4-Flash writes reasoning, not a program:** 779 of its 780 outputs are not a valid program
  (it reaches 7 of 3,030 sites), like Hy4 (96%) and gpt-oss-120b (100%) in the frontier run. Models whose outputs were
  mostly not a valid program: gpt-oss-120b 100%, Hy4-Flash 100%, Hy4 96%, Inkling-Small 88%,
  MiniMax-M3 85%, OLMo 3 7B Instruct 72%, Mistral Large 4 71%, OLMo 3 32B Instruct 63%. **Report
  Arm B per model, never pooled across these.**
- **The third run's other eleven write programs:** they reach 11% (Llama 4 Scout, `blk`) to 64%
  (GLM-5.2, `dom`) of sites, and write the familiar spelling at 2.5% (GLM-5.2, `dom`) to 35% (Llama
  4 Scout, `blk`) of those.
- **The two rates are never multiplied** (a model that reaches few sites has an unstable second
  rate: open markers in the figure, fewer than 50 sites).

---

## 8. Precision and repeatability (Table G1)

**Ties and rounding.** 1,510 of the third run's 109,080 Arm A margins are exact ties (1.38%); all
31 served models: 3,193 of 281,790 (1.13%). Phase 3.3 had none. The share of single-token margins
on the 1/32-nat grid of bf16 scores (`tables/TA1_precision.csv`):

- **Rounded:** Llama 4 Scout 1.00, GLM-5.2 1.00, Qwen4 1.00, MiMo-V2.6-Flash 1.00, GLM-5.3-Flash
  0.99, Qwen3 30B-A3B Instruct 0.98 and Thinking 0.97.
- **Partly:** Qwen3 235B-A22B Instruct 0.33, Thinking 0.31.
- **Not rounded:** Hy4-Flash 0.00 (no ties at all, like Hy4), Inkling 2 Mini 0.01, Inkling 2
  Small 0.01.

**Re-scoring.** On 2026-12-16, right after the run, 300 Arm A sites per model were scored again by
the same pinned deployments (`dev-20261215a/analysis_addenda/retest/`).

| model | same to the bit (of 300) | largest change (nats) | sign changed | of those, within 0.1 nat |
|---|---:|---:|---:|---:|
| GLM-5.2, MiMo-V2.6-Flash, Llama 4 Scout, Inkling 2 Mini, Qwen4 | 300 each | 0 | 0 | – |
| GLM-5.3-Flash | 298 | 0.37 | 0 | – |
| Hy4-Flash | 297 | 0.03 | 0 | – |
| Inkling 2 Small | 296 | 0.25 | 0 | – |
| Qwen3 30B-A3B Instruct | 276 | 0.75 | 1 | 0 |
| Qwen3 30B-A3B Thinking | 248 | 0.63 | 2 | 1 |
| **Qwen3 235B-A22B Instruct** | **77** | **1.80** | **18** | 6 |
| **Qwen3 235B-A22B Thinking** | **66** | **0.89** | **12** | 4 |

- **Eight deployments are repeatable**, five of them to the bit.
- **The two Qwen3 235B-A22B deployments are not:** three quarters of their margins change between
  two calls, and 6.0% and 4.0% change sign. The changes are small (largest 1.8 nats, against
  Mistral Large 4's 43.7 in the frontier run), so their rates are noisier, not wrong. They are
  kept and flagged, as Mistral Large 4, Gemma 4 and Qwen3.5 122B-A10B were.
- **All 31:** 7,609 of 9,300 re-scored margins identical, 133 sign changes (1.4%). Most sign
  changes, by model: Mistral Large 4 37 (12.3%), Qwen3.5 122B-A10B 20 (6.7%), Qwen3 235B-A22B
  Instruct 18 (6.0%), Gemma 4 31B 14 (4.7%), Devstral 2 13 (4.3%), Qwen3 235B-A22B Thinking 12
  (4.0%).
- **If the paper adopts a rule** (for example, leave out every deployment with more than 5% sign
  changes in the re-test), it drops Mistral Large 4, Qwen3.5 122B-A10B and Qwen3 235B-A22B
  Instruct, and with the last one Table 5's Qwen3 Instruct size pair and its one significant
  thinking pair. State the rule before applying it; that is the author's call.

---

## 9. Fertility

Computed after the scoring, beside Hy4-Flash's last cells (`tools/fertility_api.py`;
`dev-20261215a/manifests/fertility.json`). **6 tokenizers for 12 models:** the four Qwen3 models
share one with MiMo-V2.6-Flash; GLM-5.2 and GLM-5.3-Flash share one; so do Inkling 2 Mini and
Small; Hy4-Flash, Llama 4 Scout and Qwen4 have their own. **The five lexicons change the token
count by −0.7% to +8.7%** against 3DOM itself (`rel_fertility_vs_identity` 0.993–1.087), as in
the earlier runs (0.999–1.087 and 1.002–1.081) and Phase 3.3 (0.987–1.080). Reversion is not a
tokenization effect.

---

## 10. The figures and tables, redrawn (2026-12-15/16)

With 41 models in one frame, the December figures' labels overlapped. Every figure is now drawn
at the size the paper prints it (one column 7.7 cm, or the text width 16.0 cm, in 7-pt type), with
two colour groups (local checkpoints blue circles, served models vermillion squares) and no
per-model labels; every per-model number is in a LaTeX table.

| before (`paper_figures_served/`, 2026-12-10) | now (`paper_final/`) |
|---|---|
| `fig1_reversion`, `fig2_rule_effect` | `fig_table_effect`, with Tables F1 and F2 |
| `fig3_scale` | `fig_scale` (`figure*`) |
| `fig4_adaptation` | `fig_examples`, with Tables 3 and F3 |
| `fig5_generation` | `fig_generation`, with Table F4 |
| `figA1_precision`, `figA2_retest` | Table G1 |
| – | Table 5 (pairs), Table 1 (model groups), Table E1 (every model) |

The tables were checked without TeX: column counts, braces and `$` (0 problems), and widths
estimated for ACL's 11-pt type: Table 1 7.5 cm and Table 3 7.1 cm (column 7.7 cm); Tables 2, 5,
E1, F1–F4 and G1 at most 15.6 cm (text 16.0 cm). Table E1 (52 models) is set at `\footnotesize`
on a page of its own. The paper's CI build will show the real layout.

**The paper's numbers that changed** (`preamble/numbers.tex`, regenerated): `\NumServed` 19 → 31,
`\NumServedFamilies` 15 → 19, `\ServedRevWithTablePctRange` 40–51% → 40–52%,
`\ServedRuleEffectRange` +0.17 to +1.01 → +0.17 to +1.35, `\ServedRuleEffectPositive` 35 of 38 →
59 of 62. The served Kaplan–Meier ranges did not change, and no Phase 3.3 number changed. H5's
corrected test (D15) still prints a red TODO until its Sol re-run.

---

## 11. What these results do not show

- **They are exploratory.** The served models were chosen after the preregistration was drafted,
  sizes and post-training were not assigned at random, and the served models also differ in
  precision (bf16 to nvfp4) and serving.
- **No served model has a base twin,** so H4 and H5 stay Phase 3.3's alone.
- **Table 5's intervals are not corrected for 28 comparisons** (§5).
- **Arm B pairs are descriptive** (§5): the sites reached differ between the two models.
- **No closed models.** GPT, Claude and Gemini give no prompt log-probabilities, and generating
  with them was judged too costly (decided 2026-12-10). A stated limitation.

---

## 12. Where every number comes from

| what | where |
|---|---|
| every figure and table, with intervals | `phase4/results/paper_final/tables/` (T1–T7, TA1, TA2 as CSV and Markdown; the `.tex` tables) |
| the checks made before drawing (each refuses on a mismatch) | `phase4/results/paper_final/PROVENANCE.md` |
| draft captions | `phase4/results/paper_final/CAPTIONS.md` |
| the third run's rows | `phase4/results/dev-20261215a/csv/`, `merged/` (`arm_a.jsonl` gzipped: `bash phase4/results/restore_large_files.sh dev-20261215a`) |
| its re-scored sample | `phase4/results/dev-20261215a/analysis_addenda/retest/` |
| its fertility | `phase4/results/dev-20261215a/manifests/fertility.json` |
| how it was made | `phase4/scripts/finalize_paper_results.sh`; the run's [`README.md`](../../../phase4/results/dev-20261215a/README.md) has the timeline |
| the numbers in the paper's text | `papers/acl2027/preamble/numbers.tex`, generated by `phase4/scripts/paper_numbers.py` |
