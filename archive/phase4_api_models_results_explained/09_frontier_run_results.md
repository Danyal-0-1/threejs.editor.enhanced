# 09 — The frontier run, and all nineteen served models together

> **Run:** `dev-20261210a`, Phase 4's second development run, in
> [`phase4/results/dev-20261210a/`](../../phase4/results/dev-20261210a/README.md).
>
> **Date:** 2026-12-10. Scoring 09:17 → 18:28 (MST), on the laptop; the models ran on ASU Research
> Computing's servers. A mistaken `kill` stopped the run from 09:43 to 12:09 (no finished cell
> was lost).
>
> **Status:**
>
> - **Nine models complete:** 222 of 222 cells each (162 Arm A, 40 ladder, 20 Arm B).
> - **Muse Spark Open: complete except its ladder.** Its deployment returns no log-probabilities for
>   the first 1,024 tokens of any longer prompt (§10), so the scorer refused its 10 ladder cells.
>   Its Arm A and Arm B are complete and sound.
> - **GLM-5.3: stopped.** Its deployment answered 2 of 162 Arm A cells in nearly three hours. It is
>   left out of every result.
> - `validate`: "INCOMPLETE", for exactly those two. The figure script refuses any other gap.
>
> **How to read it:**
>
> - **Every number for the served models is a development result: exploratory.**
>   `phase4/PREREGISTRATION.md` is still a draft ([01 §1](01_theory.md#1-development-evidence)).
> - **Phase 3.3's numbers beside them are its registered held-out results**, on the same cells.
> - The October run (`dev-20261023a`, nine models) is in [00](00_complete_results.md). This file
>   adds the ten frontier models and then reads all nineteen served models together.

**Figures.** Both served runs, beside Phase 3.3's ten instruct models, in
[`phase4/results/paper_figures_served/`](../../phase4/results/paper_figures_served/) (open
`CAPTIONS.md` first; checks in `PROVENANCE.md`). These are the figures copied into the paper.

| figure | section | shows |
|---|---|---|
| `fig1_reversion` | §3 | reversion with and without the table, all 29 models |
| `fig2_rule_effect` | §4 | what the table does to the margin |
| `fig3_scale` | §5 | reversion against total parameters, 0.5B to about 1T |
| `fig4_adaptation` | §6 | worked examples to switch (Muse Spark Open: "not measured") |
| `fig5_generation` | §7 | free generation: reach, and the familiar spelling given reach |
| `figA1_precision`, `figA2_retest` | §8 | ties, near-zero margins, re-scoring |

---

## 1. What ran

**Models: the largest model of each lab that the ASU RC API serves for both arms** (its list and
probe of 2026-12-10, [`phase4/code/configs/voyager/`](../../phase4/code/configs/voyager/)).
Sizes and precision from the API's listing; the tokenizer column comes from the run's own
fingerprints (two models share a tokenizer when the API tokenizes a fixed reference text into the
same ids).

| model | total | active | served as | deployment | tokenizer shared with |
|---|---:|---:|---|---|---|
| Mistral Large 4 | about 1T | 52B | mxfp4 | `mistral-large-4@vllm-0.28.1rc1.dev944+gced6857af-tp8-b9cb44a1` | – |
| MiMo-V2.6-Pro | about 1T | 42B | mxfp4 | `mimo-v2-6-pro@vllm-0.28.1rc1.dev944+gced6857af-tp8-a01bdaf7` | Qwen3-Coder 30B-A3B Instruct, Beam-1.0 |
| Muse Spark Open | 816B | 42B | mxfp4 | `muse-spark-open@vllm-0.28.1rc1.dev944+gced6857af-tp8-ep-e79ecb3e` | Llama 4 Maverick |
| Hy4 | 770B | 49B | mxfp4 | `hy4@vllm-0.28.1rc1.dev944+gced6857af-tp8-db1bbf79` | – |
| Beam-1.0 | 501B | 23B | fp8 | `beam-1-0@vllm-0.28.1rc1.dev944+gced6857af-tp8-ep-8aa24f7f` | Qwen3-Coder 30B-A3B Instruct, MiMo-V2.6-Pro |
| MiniMax-M3 | 427B | 23B | mxfp4 | `minimax-m3-mxfp4@vllm-0.26.0-tp8-ep-cfb608a2` | – |
| Llama 4 Maverick | 400B | 17B | fp8 | `llama4-maverick-17b@vllm-0.26.0-tp8-e0772fe6` | Muse Spark Open |
| Inkling-Small | 276B | 12B | bf16 | `inkling-small@vllm-0.28.1rc1.dev944+gced6857af-tp8-620895d4` | gpt-oss-120b |
| Devstral 2 123B | 123B | – | fp8 | `devstral2-123b@vllm-0.26.0-tp4-03aca09a` | – |
| gpt-oss-120b | 117B | 5.1B | mxfp4 | `gpt-oss-120b@vllm-0.26.0-tp2-ep-bb0b8bb2` | Inkling-Small |
| *GLM-5.3* | *about 740B* | | *mxfp4* | *stopped: left out* | |

Not in the run: the Kimi models (K3.1 Pro, 2.8T; K2.7 Code) serve generation only, with no prompt
log-probabilities, so they cannot be scored. Closed models (GPT, Claude, Gemini) would need keys
this machine does not have.

**Cells:** exactly those of Phase 3.3's held-out run and of the October run: 2 grammar families ×
5 lexicons (`d25s3`, `d50s3`, `d75s1a`, `d75s2a`, `d75s3a`), every site: **1,515 sites per
grammar**, the same prompts, ladder, Arm B requests and seeds (config
`phase4/code/configs/dev_api_frontier.json`, hash `56285906b8ca`).

| experiment | rows (ten models) | cells | what |
|---|---:|---:|---|
| Arm A | 90,900 | 1,620 | the margin at every site: with the table, without it, and the length-matched control |
| ladder (primary) | 37,200 | 390 | 400 sites × 7 rungs (0–32 worked examples) + 3 prompt paraphrases; Muse: paraphrases only |
| Arm B | 7,800 generations | 200 | each model writes programs from natural-language requests |
| fertility | 84 | – | 7 tokenizers × 2 grammars × 6 lexicons (§9) |
| H4, H5 | – | – | not run: no served model has a base twin |

GLM-5.3's 2 Arm A cells (128 rows) are in the export but in no result.

**Measurement health:**

- **Every answer came from its model's pinned deployment:** 0 cells failed with
  `ServedModelChanged`.
- **2,389 requests were retried** (after the relaunch at 12:09: the relaunch overwrote the first
  launch's logs), almost all after a dropped connection (`RemoteDisconnected`). Every one then
  succeeded: 0 Arm A or Arm B cells failed. Hy4 had the most (687), Llama 4 Maverick the fewest
  (4); the deepest was a fourth attempt (Muse Spark Open, Inkling-Small).
- **10 cells failed, all Muse Spark Open's ladder** (§10).
- **905 of the 90,900 Arm A margins are exact ties (1.00%)** (§8).

**Time:** the models finished at Llama 4 Maverick 13:11, Devstral 2 13:54, gpt-oss-120b 13:57,
Muse Spark Open 16:00, MiMo-V2.6-Pro 16:05, Mistral Large 4 17:18, Beam-1.0 17:31, MiniMax-M3
18:06, Hy4 18:15 and Inkling-Small 18:28, side by side, two or three cells at a time each.

---

## 2. The answers in one table

| question | the ten frontier models | the October nine | Phase 3.3's ten instruct models |
|---|---|---|---|
| **Do they revert, with the table?** | **Yes, all ten.** `dom` 0.398–0.504, `blk` 0.436–0.508 | `dom` 0.404–0.466, `blk` 0.410–0.512 | `dom` 0.400–0.523, `blk` 0.436–0.529 |
| **Does the table help?** | **Yes, not enough.** +0.17 to +1.01 nats against no table; interval above zero in 18 of 20 groups; reversion falls by 0.8–12.1 points (`dom`), 3.0–11.9 (`blk`) | +0.34 to +0.86; 17 of 18 | +0.16 to +0.60; 19 of 20 |
| **Does size help?** | **No.** Models of 117B to about 1T revert as often as Phase 3.3's 0.5B one (0.445 / 0.441) | no trend (Qwen3.5 27B → 397B) | no trend, 0.5–72B (D11) |
| **Worked examples** | They switch eight of the nine measured: median 1.10–8.00 examples (`dom`), 1.99–9.44 (`blk`). **gpt-oss-120b does not reach a median within 32** | `dom` 1.68–7.27, `blk` 1.89–15.33 | `dom` 1.54–4.53, `blk` 3.15–11.22 |
| **Never switched within 32 examples** | 147 of 770 (19%) `dom`, 191 of 866 (22%) `blk` | 19% / 23% | 16% / 21% |
| **Free generation (Arm B)** | **Five models mostly write reasoning, not a program** (71–100% of outputs do not parse). The four that write programs reach 34–52% of sites and write the familiar spelling at 5–15% of those | reach 0.009–0.541 | reach 0.029–0.328; familiar given reached 0.149–0.265 |
| **Precision** | 905 ties in 90,900 margins (1.00%); four deployments return unrounded scores | 778 in 81,810 (0.95%) | 0 ties |
| **Repeatability (300 sites re-scored per model)** | 2,490 of 3,000 margins identical; 61 changed sign, 37 of them Mistral Large 4's (§8: its deployment is not repeatable) | 2,061 of 2,700; 39 | – |

The October column's medians are D14's exact ones (Phase 3.3's too): see
[08 §6](08_issues_and_superseded_numbers.md) and
[`../december_2026_fixes_and_frontier_run.md`](../../explanations/phase4/december_2026_fixes_and_frontier_run.md) §1.

---

## 3. Reversion: how often the familiar spelling wins

The share of the 1,515 sites per grammar where the familiar spelling scores higher than the
correct one (M < 0). A tie is not a reversion. 95% template-cluster bootstrap, B = 2,000.

| model | `dom` with the table | without | `blk` with the table | without |
|---|---|---:|---|---:|
| Mistral Large 4 | 0.479 [0.428, 0.525] | 0.573 | 0.486 [0.443, 0.527] | 0.574 |
| MiMo-V2.6-Pro | 0.443 [0.398, 0.485] | 0.526 | 0.438 [0.395, 0.480] | 0.537 |
| Muse Spark Open | 0.465 [0.425, 0.507] | 0.523 | 0.470 [0.423, 0.519] | 0.544 |
| Hy4 | 0.419 [0.374, 0.462] | 0.540 | 0.441 [0.398, 0.480] | 0.543 |
| Beam-1.0 | 0.465 [0.413, 0.515] | 0.537 | 0.451 [0.405, 0.494] | 0.514 |
| MiniMax-M3 | 0.455 [0.416, 0.493] | 0.549 | 0.505 [0.465, 0.546] | 0.573 |
| Llama 4 Maverick | 0.398 [0.355, 0.445] | 0.508 | 0.457 [0.414, 0.501] | 0.552 |
| Inkling-Small | 0.479 [0.432, 0.522] | 0.585 | 0.436 [0.399, 0.471] | 0.555 |
| Devstral 2 123B | 0.453 [0.420, 0.487] | 0.514 | 0.437 [0.402, 0.477] | 0.518 |
| gpt-oss-120b | 0.504 [0.466, 0.542] | 0.512 | 0.508 [0.468, 0.547] | 0.538 |

- **Every frontier model reverts at about 40–50% of sites with the table**, as every model of both
  earlier groups did. Without the table: `dom` 0.508–0.585, `blk` 0.514–0.574.
- **gpt-oss-120b barely uses the table:** 0.504 with it, 0.512 without (`dom`).
- All 29 models' rates are in `tables/T2_reversion.csv`, with the length-matched control.

---

## 4. The rule effect: what the table does to the margin

The mean change in the margin M (nats) when the table is added, against the prompt without it and
against the length-matched control. 95% template-cluster bootstrap.

| model | `dom` vs none | `dom` vs length-matched | `blk` vs none | `blk` vs length-matched |
|---|---|---|---|---|
| Mistral Large 4 | +0.451 [−0.013, +0.905] | +0.522 [+0.056, +1.004] | +0.888 [+0.460, +1.352] | +0.835 [+0.365, +1.327] |
| MiMo-V2.6-Pro | +0.470 [+0.322, +0.615] | +0.469 [+0.327, +0.611] | +0.494 [+0.342, +0.642] | +0.446 [+0.293, +0.608] |
| Muse Spark Open | +0.234 [+0.092, +0.375] | +0.194 [+0.055, +0.333] | +0.307 [+0.168, +0.454] | +0.308 [+0.170, +0.450] |
| Hy4 | +0.808 [+0.527, +1.106] | +0.775 [+0.505, +1.068] | +0.704 [+0.422, +1.014] | +0.654 [+0.358, +0.966] |
| Beam-1.0 | +0.380 [+0.234, +0.535] | +0.395 [+0.248, +0.548] | +0.360 [+0.190, +0.525] | +0.367 [+0.200, +0.538] |
| MiniMax-M3 | +0.495 [+0.268, +0.723] | +0.469 [+0.238, +0.705] | +0.470 [+0.240, +0.729] | +0.484 [+0.262, +0.739] |
| Llama 4 Maverick | +0.882 [+0.613, +1.175] | +0.955 [+0.667, +1.247] | +1.014 [+0.663, +1.368] | +1.107 [+0.740, +1.491] |
| Inkling-Small | +0.964 [+0.758, +1.196] | +0.995 [+0.785, +1.233] | +0.951 [+0.716, +1.200] | +1.013 [+0.762, +1.269] |
| Devstral 2 123B | +0.269 [+0.136, +0.410] | +0.246 [+0.115, +0.380] | +0.350 [+0.187, +0.537] | +0.340 [+0.172, +0.524] |
| gpt-oss-120b | +0.168 [−0.002, +0.358] | +0.183 [+0.030, +0.357] | +0.196 [+0.001, +0.404] | +0.141 [−0.033, +0.329] |

- **The table moves every frontier model toward the correct spelling:** +0.17 to +1.01 nats
  against no table. The interval is above zero in 18 of 20 model × grammar groups; the two that
  touch zero are Mistral Large 4 `dom` and gpt-oss-120b `dom`. Against the length-matched control:
  19 of 20.
- **All nineteen served models:** above zero in 35 of 38 groups against no table, and 35 of 38
  against the length-matched control. Phase 3.3: 19 of 20.
- **A larger rule effect does not mean less reversion.** Inkling-Small has the largest `dom` effect
  (+0.96) and still reverts at 0.479 there with the table (0.585 without): the table moves the
  margins, but carries only about one site in ten across zero.

---

## 5. Size: no help up to about 1T

[`fig3_scale`](../../phase4/results/paper_figures_served/fig3_scale.png) puts every instruct
model of both phases on one axis of total parameters, 0.5B to about 1T.

- The ten frontier models (117B to about 1T) revert with the table at `dom` 0.398–0.504 and `blk`
  0.436–0.508.
- Phase 3.3's smallest model, Qwen2.5-Coder 0.5B Instruct, reverts at 0.445 / 0.441.
- Phase 3.3's 0.5–72B instruct models span `dom` 0.400–0.523, `blk` 0.436–0.529.

So a two-thousand-fold range of size leaves reversion inside the same band. This is an
association across different labs, precisions and training recipes, not a controlled size
experiment: within one family, Phase 3.3's registered scale analysis (D11) found no trend either.

---

## 6. Worked examples: the ladder

400 sites per model (195 `dom`, 205 `blk`), the same sites at every rung, with 0, 1, 2, 4, 8, 16
and 32 leak-free worked examples. Kaplan–Meier over the sites wrong with no example (M < 0 at
k = 0); a site that never switches by 32 is censored. Medians in exact arithmetic (D14).

| model | `dom` median [95% CI] | never switched | `blk` median [95% CI] | never switched | reversion at 32 examples (`dom` / `blk`) |
|---|---|---:|---|---:|---|
| Mistral Large 4 | 1.67 [1.04, 2.58] | 7 of 81 | 1.99 [1.06, 4.35] | 16 of 96 | 0.231 / 0.215 |
| MiMo-V2.6-Pro | 3.87 [1.79, 10.57] | 9 of 70 | 6.71 [1.38, 9.33] | 10 of 80 | 0.159 / 0.176 |
| Muse Spark Open | not measured | – | not measured | – | – |
| Hy4 | 1.10 [0.90, 1.99] | 10 of 73 | 3.64 [1.97, 5.68] | 11 of 84 | 0.190 / 0.210 |
| Beam-1.0 | 2.66 [1.79, 3.73] | 11 of 101 | 3.45 [2.15, 8.56] | 10 of 102 | 0.179 / 0.195 |
| MiniMax-M3 | 1.78 [1.20, 3.60] | 7 of 90 | 3.75 [2.00, 8.00] | 13 of 107 | 0.179 / 0.205 |
| Llama 4 Maverick | 8.00 [3.14, 12.80] | 13 of 76 | 9.44 [5.60, 13.54] | 17 of 104 | 0.246 / 0.259 |
| Inkling-Small | 2.91 [1.65, 8.00] | 18 of 92 | 9.12 [6.00, 16.00] | 27 of 93 | 0.267 / 0.259 |
| Devstral 2 123B | 5.68 [2.33, 10.67] | 17 of 88 | 8.40 [3.13, 12.51] | 17 of 95 | 0.251 / 0.263 |
| gpt-oss-120b | not reached | 55 of 99 | not reached | 70 of 105 | 0.436 / 0.468 |

- **Examples work for eight of the nine measured models**, about as they did for Phase 3.3's:
  median 1.10–8.00 (`dom`), 1.99–9.44 (`blk`); at 32 examples 0.159–0.267 of sites still revert.
- **gpt-oss-120b is the exception.** More than half its initially wrong sites never switch within
  32 examples (55 of 99, 70 of 105), and at 32 examples it still reverts at 0.436 / 0.468. With the
  table alone it barely moved either (§3, §4). It is scored, like every model here, from raw text
  with no chat template; gpt-oss is trained to answer inside its own chat format, so this may
  describe the model outside that format more than the model itself.
- **Muse Spark Open: not measured** (§10). Its row in `fig4_adaptation` says so.

---

## 7. Free generation (Arm B): five models write reasoning, not a program

Each model writes a 3DOM program, greedily, from a natural-language request, with the table and
four worked examples in the prompt (raw text, 192 new tokens at most). A program reaches a site
when it equals the target up to that site; it reverts there if it writes the familiar spelling.

| model | outputs that do not parse (of 780) | correct programs | `dom` reach | `dom` familiar given reached | `blk` reach | `blk` familiar given reached |
|---|---:|---:|---|---|---|---|
| Mistral Large 4 | 554 (71%) | 52 | 0.083 [0.056, 0.112] | 0.096 [0.045, 0.163] | 0.256 [0.213, 0.305] | 0.070 [0.046, 0.097] |
| MiMo-V2.6-Pro | 118 (15%) | 292 | 0.453 [0.395, 0.514] | 0.052 [0.036, 0.071] | 0.457 [0.413, 0.507] | 0.071 [0.053, 0.088] |
| Muse Spark Open | 121 (16%) | 323 | 0.516 [0.452, 0.580] | 0.070 [0.051, 0.092] | 0.498 [0.446, 0.554] | 0.082 [0.065, 0.102] |
| Hy4 | 747 (96%) | 22 | 0.036 [0.020, 0.054] | 0.056 [0.000, 0.130] | 0.133 [0.101, 0.171] | 0.040 [0.014, 0.073] |
| Beam-1.0 | 139 (18%) | 289 | 0.476 [0.425, 0.527] | 0.054 [0.039, 0.071] | 0.398 [0.352, 0.445] | 0.101 [0.078, 0.127] |
| MiniMax-M3 | 666 (85%) | 28 | 0.038 [0.021, 0.057] | 0.298 [0.173, 0.444] | 0.094 [0.068, 0.125] | 0.224 [0.145, 0.306] |
| Llama 4 Maverick | 378 (48%) | 104 | 0.167 [0.128, 0.212] | 0.194 [0.130, 0.267] | 0.209 [0.172, 0.252] | 0.208 [0.154, 0.271] |
| Inkling-Small | 684 (88%) | 21 | 0.029 [0.014, 0.048] | 0.227 [0.121, 0.387] | 0.095 [0.072, 0.119] | 0.236 [0.168, 0.315] |
| Devstral 2 123B | 110 (14%) | 226 | 0.376 [0.320, 0.436] | 0.116 [0.087, 0.146] | 0.344 [0.299, 0.393] | 0.146 [0.112, 0.184] |
| gpt-oss-120b | 780 (100%) | 0 | 0.000 [0.000, 0.000] | – | 0.002 [0.000, 0.006] | 0.333 [0.000, 0.500] |

**What the failures are.** They are not wrong programs. Read from `csv/arm_b_generations.csv`:

- gpt-oss-120b starts every answer with its reasoning ("We need to produce a 3DOM program for the
  request…").
- Hy4 writes notes to itself ("Need output exactly one 3DOM program on one line…").
- Mistral Large 4 writes `[THINK]` and its reasoning after a few tokens, or repeats `$S` until the
  token limit.
- MiniMax-M3 and Inkling-Small restate the table ("sigil is $S, class sigil is #…") or comment
  on the example after the program, on the same line.

**What follows.**

- For these five models, **reach measures whether the model writes a program at all**, not how
  far it follows the lexicon. Their "familiar given reached" rests on few sites (gpt-oss-120b: 3).
- **The four that write programs** (Muse Spark Open, MiMo-V2.6-Pro, Beam-1.0, Devstral 2) reach
  34–52% of sites and write the familiar spelling at only 5–15% of those, below Phase 3.3's
  15–27%. Their worked examples and table are in the prompt, as in Phase 3.3.
- **Pooled numbers mislead here.** The frontier pool (reach 7,058 of 30,300, 23.3%; familiar given
  reached 703 of 7,058, 10.0%) mixes the two kinds. Report per model.

---

## 8. Precision: rounding, ties and re-scoring

**Ties.** 905 of 90,900 Arm A margins are exact ties (1.00%; all nineteen served models: 1,683 of
172,710, 0.97%). Phase 3.3 computed its output layer in fp32 and had none.

**Rounded or not.** The share of single-token margins that fall on the 1/32-nat grid of bf16
scores (`tables/TA1_precision.csv`):

- **Rounded (bf16 log-probabilities):** Llama 4 Maverick 1.00, MiniMax-M3 1.00, MiMo-V2.6-Pro 1.00,
  Inkling-Small 1.00, Devstral 2 0.93, gpt-oss-120b 0.80.
- **Not rounded:** Hy4 0.00 (no ties at all), Mistral Large 4 0.01, Muse Spark Open 0.01,
  Beam-1.0 0.01.

**Re-scoring.** After the run, 300 Arm A sites per model (with the table, a fixed random sample)
were scored again by the same pinned deployments (`analysis_addenda/retest/`, Table A2,
`figA2_retest`).

| model | same to the bit (of 300) | median change | 95th percentile | largest | sign changed | of those, within 0.1 nat |
|---|---:|---:|---:|---:|---:|---:|
| Llama 4 Maverick, MiniMax-M3, MiMo-V2.6-Pro, Hy4, Beam-1.0 | 300 each | 0 | 0 | 0 | 0 | – |
| Inkling-Small | 298 | 0 | 0 | 0.84 | 1 | 0 |
| Muse Spark Open | 217 | 0 | 0.19 | 2.24 | 5 | 4 |
| gpt-oss-120b | 146 | 0.03 | 0.63 | 2.15 | 5 | 1 |
| Devstral 2 123B | 98 | 0.08 | 0.38 | 0.56 | 13 | 6 |
| **Mistral Large 4** | 231 | 0 | **22.48** | **43.68** | **37** | 0 |

- **Five deployments answered the same request identically every time.** In all, 2,490 of 3,000
  re-scored margins were identical to the bit, and 61 changed sign (all nineteen served models:
  4,551 and 100 of 5,700).
- **Mistral Large 4's deployment is not repeatable.** 69 of its 300 margins changed, 61 of them by
  more than 1 nat and some by more than 40, and 37 (12.3%) changed sign; none of those was near
  zero. Its run margins show the same fault: 10.9% of them are larger than 10 nats in size and 4.6%
  larger than 20, where every other frontier model has at most 1.5% above 10 and none above 20.
  Some of its answers are not the model's scores: the deployment returns very different
  log-probabilities for the same text.
- **What that means for its numbers.** Mistral Large 4's Arm A rates are pulled toward chance, and
  its intervals are the widest of the ten (its `dom` rule effect, +0.451 [−0.013, +0.905], is one of
  the two that touch zero). Treat its numbers as unreliable. It is kept in the figures, as Gemma 4
  (14 sign changes, largest change 10.7 nats) and Qwen3.5 122B-A10B (20) were in October, and
  flagged here. Leaving it out is the author's decision. A stated rule would be fairer than a
  choice made after seeing the results: for example, leaving out every deployment with more than
  5% sign changes in the re-test would drop Mistral Large 4 (12.3%) and Qwen3.5 122B-A10B (6.7%).

---

## 9. Fertility: the respelling does not lengthen the text

Fertility was skipped during the run (`run.py dev fertility` needs every model, and GLM-5.3 did
not answer) and computed after it with `tools/fertility_api.py`: the same rows, the same code
(`fertility.compute`), GLM-5.3 left out (`manifests/fertility_provenance.json`).

- **7 tokenizers for 10 models:** Llama 4 Maverick and Muse Spark Open share one, as do
  gpt-oss-120b and Inkling-Small, and Beam-1.0 and MiMo-V2.6-Pro (with the October run's
  Qwen3-Coder 30B-A3B).
- **The five lexicons change the token count by −0.1% to +8.7%** against 3DOM itself
  (`rel_fertility_vs_identity` 0.999–1.087), as in the October run (1.002–1.081) and Phase 3.3
  (0.987–1.080). Reversion is not a tokenization effect.

---

## 10. The two deployments that could not be used in full

**GLM-5.3.** Its requests timed out (150 s) one after another: 455 retries, up to the seventh
attempt, and 2 of 162 Arm A cells in 2 h 49 min. Stopped at 12:07 and left out of every result
(`--exclude asu-rc/glm-5-3`).

**Muse Spark Open's ladder.** All 10 ladder cells failed at 15:03–15:23 with
`position 1 has no log-probability for its own token`. Probed by hand afterwards, through the
pipeline's own scorer, with prompts of a repeated line:

| prompt tokens | positions without a log-probability |
|---:|---|
| 180 | none |
| 1,080 | 1–1,024 |
| 2,160 | 1–2,048 |
| 4,500 | 1–4,096 |
| 18,000 | 1–17,408 |

- **The deployment drops every full block of 1,024 prompt tokens:** an n-token prompt comes back
  without log-probabilities for its first 1,024 × ⌊n / 1,024⌋ tokens.
- **The ladder's prompts carry up to 32 worked examples** and pass 1,024 tokens, so they fail.
  A re-run fails the same way.
- **Muse's finished cells are sound:** the scorer checks that every position of every scored text
  has its own log-probability, and refuses otherwise.
- **The decision:** keep Muse in Arm A and Arm B, and leave it out of the ladder results only
  (`paper_figures_api.py --exclude-ladder`, with the reason in the captions and `PROVENANCE.md`).
  The alternative, scoring only the positions the margin uses, would change scoring code in the
  middle of a run and lean on a deployment known to be faulty.

---

## 11. What this run does not show

- **It is not confirmatory.** The served models are development models now. A confirmatory test
  of them needs new held-out material (new lexicons), as [06 §5](../../explanations/phase4/writing/phase4_06_publishability_and_paper.md)
  proposes.
- **It is not a size experiment.** The models differ in lab, data, precision and architecture.
- **It does not test H4 or H5.** No served model has a base twin.
- **Arm B does not measure reversion for the five models that write reasoning** (§7).
- **The served scores are not bit-stable** (§8): batching on the server changes the arithmetic.
- **Every model is used from raw text, with no chat template**, as in Phase 3.3: the same
  measurement for all, but not each model's own chat format.

---

## 12. Where every number comes from

| what | file |
|---|---|
| the tables above | `phase4/results/paper_figures_served/tables/` (`T1_models`–`T6_ladder`, `TA1_precision`, `TA2_retest`) |
| the checks every number passed | `phase4/results/paper_figures_served/PROVENANCE.md` |
| the run's own export | `phase4/results/dev-20261210a/csv/` (19 CSVs), `reports/` |
| times, incidents, retries | `phase4/results/dev-20261210a/README.md`, `logs/` |
| fertility | `phase4/results/dev-20261210a/manifests/fertility.json`, `fertility_provenance.json` |
| re-scoring | `phase4/results/dev-20261210a/analysis_addenda/retest/` |
| the commands | `bash phase4/scripts/finalize_served_results.sh` (the finalize log: `logs/finalize.log`) |
