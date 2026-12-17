# The results, in full

*Every result of the research in one place, final as of 2026-12-16: Phase 3.3's preregistered
held-out run (21 checkpoints, 0.5B to 72B) and Phase 4's three exploratory runs of served models
(31 models, 7B to about 1T). Companion to [`experiment_theory.md`](experiment_theory.md) (what each
result means) and [`experiment_math.md`](experiment_math.md) (how each number is computed). Written
2026-12-17. It merges the served-model results of `api_models_results_explained/` (now in
[`archive/`](../../../archive/phase4_api_models_results_explained/00_complete_results.md)) with Phase
3.3's.*

> **Two things can still change a number here.** The D15 re-run of H5 on Sol, and the author's
> decision on the three served deployments that do not repeat their own scores. §12 lists exactly
> which numbers each one touches, and which it cannot touch.

### Jump to a topic

- [How to read it](#0-how-to-read-this-file) · [in one table](#1-the-results-in-one-table) · [what ran](#2-what-ran)
- [reversion and the table](#3-reversion-and-the-token-table) · [the rule effect](#4-the-rule-effect-the-registered-measure) · [H4](#5-h4-the-base-model-predicts-where-its-instruct-twin-fails) · [scale and pairs](#6-scale-and-two-sizes-of-one-lab)
- [worked examples](#7-worked-examples) · [free generation](#8-free-generation-arm-b) · [repair](#9-repair-h5) · [served-model checks](#10-served-models-precision-repeatability-fertility) · [robustness](#11-robustness-wording-and-tokenization)
- [what can still change](#12-what-can-still-change) · [superseded numbers](#13-superseded-numbers) · [sources](#14-where-every-number-comes-from)

---

## 0. How to read this file

- **Two kinds of evidence.** *Registered* marks Phase 3.3's confirmatory results: decided before
  the held-out data existed, frozen, then tested once
  ([`experiment_theory.md` §13](experiment_theory.md#13-making-a-result-confirmatory)). Everything
  else is *exploratory*: every served-model number (Phase 4's preregistration is still a draft) and
  every check added after the held-out results were seen.
- **The same sites for everyone.** Every model, local or served, met the same 3,030 decision sites:
  1,515 per grammar (`dom`, `blk`) under the five held-out lexicons (`d25s3`, `d50s3`, `d75s1a`,
  `d75s2a`, `d75s3a`), with the same prompts, worked examples and requests. Only the model changes
  from row to row.
- **The conventions.** Reversion is the share of sites with $M<0$; a tie ($M=0$, which only served
  models produce) is not a reversion. Grammars are never pooled. Every interval is a 95%
  template-cluster bootstrap ($B=2000$, seed 20261002;
  [`experiment_math.md` §11](experiment_math.md#11-cluster-bootstrap-and-confidence-intervals)).
  Kaplan–Meier medians are exact (deviation D14,
  [`experiment_math.md` §10.10](experiment_math.md#1010-a-floating-point-trap-in-the-median)).
- **Groups in the tables.** `3.3` = Phase 3.3's ten instruct checkpoints (run on Sol, each with a
  base twin); `Oct`, `Frontier`, `Third` = the served models of `dev-20261023a`, `dev-20261210a` and
  `dev-20261215a`.
- **Long tables are folded.** Click a *show* line to open one.

---

## 1. The results in one table

| question | Phase 3.3: 21 checkpoints, 0.5B–72B (registered unless marked) | 31 served models, 7B to about 1T (exploratory) | in the paper |
|---|---|---|---|
| Do models revert with the full token table in the prompt? | **Yes.** 40–56% of sites (40–53% for the ten instruct models) | **Yes.** 40–52% | §5.1 |
| Does the table help? | Every model: +0.16 to +0.60 nats; 263 of 420 per-lexicon intervals above zero, none below; it lowers reversion in 41 of 42 model × grammar groups | Every model: +0.17 to +1.35 nats, interval above zero in 59 of 62 groups; it lowers reversion in 31 of 31, in both grammars | §5.1 |
| Is it the table's content or its length? | Content: a length-matched filler changes reversion by +0.5 / +0.35 points (median instruct model) | Content: the filler changes it by −0.2 points (median) | §5.1 |
| Does the base model predict where its instruct twin fails? (H4) | **Yes, 20 of 20 tests:** AUROC 0.76–0.96; beats identity by +0.26 to +0.46 and length by +0.14 to +0.49 | not testable: no served model has a base twin | §5.2 |
| Is that inheritance, or shared difficulty? | *Exploratory:* the own base beats a consensus of other-lineage bases in 20 of 20 groups, by +0.12 to +0.35 (median +0.21); the consensus carries a median 46% of the own base's signal | – | §5.2 |
| Does size help? | No reversion trend 0.5B–32B (D11): −1.4 [−4.4, +1.7] (`dom`) and −1.3 [−4.4, +1.7] (`blk`) points per tenfold; H4's AUROC falls by 0.081 per tenfold in `dom` (Holm p < 0.003) | No trend to about 1T; within one lab, 1 of 11 size pairs changes in both grammars (Inkling 2, −8 points, with a change of precision) | §5.3 |
| Thinking against instruct, same weights | – | Thinking reverts slightly more: 6 of 6 estimates positive (+1.2 to +5.1 points), 1 interval excludes zero | §5.7 |
| Worked examples: median examples to the first switch (`k*`, Kaplan–Meier, exact) | `dom` 1.4–4.5, `blk` 3.2–11.6; 18% of initially wrong sites never switch within 32 | `dom` 1.1–8.0, `blk` 1.9–15.3; gpt-oss-120b reaches no median; 17% / 21% never switch | §5.4 |
| Does a switch last? | *Exploratory:* among sites that switch, the first switch comes after a median 2.06 examples, a lasting one after 8; 31% of switched sites fall back, by a median −0.76 nats | – | §5.4 |
| Free generation (Arm B) | reach 13.5%; the familiar spelling at 19.8% of the sites reached; verb > keyword > sigil | reach 25.1%; familiar at 12.0% of those; eight models mostly write something that is not a program | §5.5 |
| Repair (H5) | targeted no better than random on the registered test (`dom` −0.77 [−1.96, +0.40], `blk` −0.04 [−1.19, +1.12]), **but 84 of 100 targeted cells were scored with another model's repair: the D15 re-run is pending**; complete respelling: 47.7% → 15.5% at the repaired sites, 0 silent errors | not testable | §5.6 |
| Precision of the measurement | fp32 output head: 0 ties in 190,890 margins | 3,193 ties in 281,790 margins (1.13%); re-scored: 7,609 of 9,300 margins identical, 133 changed sign | App. G |
| Robustness to the prompt's wording | three wordings: reversion stays within 0.42–0.62; per model the range is 0.010–0.132 | – | App. |

---

## 2. What ran

| run | what | models | cells | rows | compute | status |
|---|---|---|---|---|---|---|
| `dev-20261006a` | Phase 3.3 development: `dom` × 4 development lexicons, 852 sites | 4 (Qwen2.5-Coder 0.5B and 1.5B, base and instruct) | Arm A 192, ladder 112 | Arm A 10,224; ladder 16,000 | Sol A100 | frozen 2026-10-07 |
| `heldout-20261007a` | **Phase 3.3 held-out, registered**: both grammars × 5 held-out lexicons, 3,030 sites | 21 checkpoints, 0.5B–72B: 10 base/instruct pairs + StarCoder2-3B | Arm A 3,402; ladder 840; Arm B 200; H5 3,780 | Arm A 190,890; ladder 84,000; Arm B 7,800 programs; H5 212,100 | 40.8 A100 GPU-hours | complete 2026-10-09 |
| `dev-20261023a` | Phase 4, first served run (exploratory) | 9 served | Arm A 1,458; ladder 360; Arm B 180 | Arm A 81,810; ladder 36,000; Arm B 7,020 | the laptop and the ASU RC API, 5 h 56 min | complete |
| `dev-20261210a` | the frontier run: the largest model of each lab (exploratory) | 10 served (GLM-5.3 left out: it did not answer) | Arm A 1,620; ladder 390; Arm B 200 | Arm A 90,900; ladder 37,200; Arm B 7,800 | 9 h 11 min, less 2 h 26 min stopped | complete; Muse Spark Open has no ladder |
| `dev-20261215a` | the third run: within-lab sizes, instruct and thinking (exploratory) | 12 served | Arm A 1,944; ladder 480; Arm B 240 | Arm A 109,080; ladder 48,000; Arm B 9,360 | 2026-12-15 08:59 → 12-16 08:55 | complete, nothing left out |
| `dev-20261211-h5fix` | **D15**: H5's 100 targeted cells re-scored, each model with its own repair | Phase 3.3's 10 instruct checkpoints | the targeted arm only | – | about 1–2 A100-hours on Sol | **pending** (§12.1) |

**The 31 served models.** The served name says which deployment answered (the full pin, with the
server build and hash, is in [`phase4/results/model_pins.json`](../../../phase4/results/model_pins.json)).
"Active" is a mixture of experts' parameters used per token.

<details><summary>show the 31 served models</summary>

| model | family | run | total B | active B | served as | served name |
|---|---|---|---:|---:|---|---|
| OLMo 3 7B Instruct | OLMo 3 | Oct | 7 | – | not stated | `olmo3-7b-instruct` |
| OLMo 3 32B Instruct | OLMo 3 | Oct | 32 | – | not stated | `olmo3-32b-instruct` |
| OLMo 3 32B Think | OLMo 3 | Oct | 32 | – | not stated | `olmo3-32b-think` |
| Qwen3-Coder 30B-A3B Instruct | Qwen3-Coder | Oct | 30 | 3 | bf16 | `qwen3-coder-30b-a3b-instruct` |
| Qwen3.5 27B | Qwen3.5 | Oct | 27 | – | fp8 | `qwen35-27b-fp8` |
| Qwen3.5 122B-A10B | Qwen3.5 | Oct | 122 | 10 | fp8 | `qwen35-122b-a10b-fp8` |
| Qwen3.5 397B-A17B | Qwen3.5 | Oct | 397 | 17 | fp8 | `qwen35-397b-a17b-fp8` |
| Gemma 4 31B | Gemma 4 | Oct | 31 | – | bf16 | `gemma4-31b-it` |
| DeepSeek-V4.1-Flash | DeepSeek-V4.1 | Oct | 550 | – | mxfp4 | `deepseek-v4-1-flash` |
| Llama 4 Scout | Llama 4 | Third | 109 | 17 | bf16 | `llama4-scout-17b` |
| Llama 4 Maverick | Llama 4 | Frontier | 400 | 17 | fp8 | `llama4-maverick-17b` |
| Muse Spark Open | Muse | Frontier | 816 | 42 | mxfp4 | `muse-spark-open` |
| Mistral Large 4 | Mistral Large | Frontier | about 1,000 | 52 | mxfp4 | `mistral-large-4` |
| Devstral 2 123B | Devstral 2 | Frontier | 123 | – | fp8 | `devstral2-123b` |
| gpt-oss-120b | gpt-oss | Frontier | 117 | 5.1 | mxfp4 | `gpt-oss-120b` |
| GLM-5.3-Flash | GLM-5 | Third | 320 | 18 | fp8 | `glm-5-3-flash` |
| GLM-5.2 | GLM-5 | Third | 740 | – | mxfp4 | `glm-5-2-mxfp4` |
| MiniMax-M3 | MiniMax | Frontier | 427 | 23 | mxfp4 | `minimax-m3-mxfp4` |
| MiMo-V2.6-Flash | MiMo-V2 | Third | 309 | 15 | mxfp4 | `mimo-v2-6-flash` |
| MiMo-V2.6-Pro | MiMo-V2 | Frontier | about 1,000 | 42 | mxfp4 | `mimo-v2-6-pro` |
| Hy4-Flash | Hy4 | Third | 220 | 12 | fp8 | `hy4-flash` |
| Hy4 | Hy4 | Frontier | 770 | 49 | mxfp4 | `hy4` |
| Beam-1.0 | Beam | Frontier | 501 | 23 | fp8 | `beam-1-0` |
| Inkling-Small | Inkling | Frontier | 276 | 12 | bf16 | `inkling-small` |
| Qwen3 30B-A3B Instruct | Qwen3 | Third | 30 | 3 | not stated | `qwen3-30b-a3b-instruct-2507` |
| Qwen3 30B-A3B Thinking | Qwen3 | Third | 30 | 3 | not stated | `qwen3-30b-a3b-thinking-2507` |
| Qwen3 235B-A22B Instruct | Qwen3 | Third | 235 | 22 | not stated | `qwen3-235b-a22b-instruct-2507` |
| Qwen3 235B-A22B Thinking | Qwen3 | Third | 235 | 22 | not stated | `qwen3-235b-a22b-thinking-2507` |
| Inkling 2 Mini | Inkling 2 | Third | 26 | 3.4 | bf16 | `inkling2-mini` |
| Inkling 2 Small | Inkling 2 | Third | 594 | 17 | nvfp4 | `inkling2-small` |
| Qwen4 35B-A3B | Qwen4 | Third | 35 | 3 | bf16 | `qwen4-35b-a3b` |

</details>

**Phase 3.3's 21 checkpoints:** Qwen2.5-Coder 0.5B, 1.5B, 3B, 7B, 14B and 32B, Qwen2.5-72B,
DeepSeek-Coder 1.3B and 33B and Llama-3.2-1B, each as base and instruct, and StarCoder2-3B (base
only). Pinned to a git revision of their weights, scored with an fp32 output head.

---

## 3. Reversion and the token table

*Paper §5.1. Registered for Phase 3.3; exploratory for the served models.*
The measurement: [`experiment_theory.md` §6](experiment_theory.md#6-measuring-a-preference-arm-a);
the arithmetic: [`experiment_math.md` §4](experiment_math.md#4-margin-risk-reversion-rate-and-the-rule-effect).

**What it shows.**

- **With the table, every model reverts at 40–53% of sites** (the 41 post-trained models: `dom`
  39.8–52.3%, `blk` 41.0–52.9%). Phase 3.3's 21 checkpoints, base models included: 40.0–55.8%.
  Served models: `dom` 39.8–51.4%, `blk` 41.0–51.9%.
- **Without it, 46–63%:** Phase 3.3's instruct models 46.1–61.0%, the served 46.4–63.0%; the 21
  checkpoints 46–66%.
- **The table lowers reversion in 40 of 41 models in `dom` and 41 of 41 in `blk`**, by a median 6.3
  and 7.2 points. The served models: 31 of 31 in both grammars, median 6.9 and 7.9 points (0.8 to
  16.4 in `dom`, 3.0 to 16.1 in `blk`). Phase 3.3's instruct models: 9 of 10 and 10 of 10, median 4.4
  and 6.1. The one exception: Qwen2.5-Coder-7B-Instruct in `dom` (0.504 → 0.519, +1.5 points).
- **A filler of the same length does nothing:** served median −0.2 points against no table;
  Phase 3.3 +0.5 (`dom`) and +0.35 (`blk`). What helps is what the table says.
- **Helping is not steering.** The table moves a margin by a fraction of a nat on average; only
  sites near zero change side, and most sites are decided firmly. In the October run, only 5–21% of
  a served model's margins lay within 0.5 nat of zero without the table.

**Every post-trained model** (with the table, with its 95% interval; without it; with the
length-matched filler):

<details><summary>show the 41 models</summary>

| group | model | `dom` with the table [95% CI] | without | filler | `blk` with the table [95% CI] | without | filler |
|---|---|---|---:|---:|---|---:|---:|
| 3.3 | Qwen2.5-Coder 0.5B Instruct | 0.445 [0.412, 0.478] | 0.488 | 0.492 | 0.441 [0.405, 0.479] | 0.493 | 0.506 |
| 3.3 | Qwen2.5-Coder 1.5B Instruct | 0.462 [0.417, 0.508] | 0.513 | 0.523 | 0.521 [0.469, 0.572] | 0.575 | 0.565 |
| 3.3 | Qwen2.5-Coder 3B Instruct | 0.475 [0.427, 0.523] | 0.510 | 0.527 | 0.490 [0.439, 0.539] | 0.516 | 0.512 |
| 3.3 | Qwen2.5-Coder 7B Instruct | 0.519 [0.473, 0.567] | 0.504 | 0.521 | 0.481 [0.433, 0.530] | 0.553 | 0.557 |
| 3.3 | Qwen2.5-Coder 14B Instruct | 0.459 [0.420, 0.498] | 0.493 | 0.488 | 0.436 [0.385, 0.485] | 0.525 | 0.529 |
| 3.3 | Qwen2.5-Coder 32B Instruct | 0.400 [0.353, 0.444] | 0.461 | 0.466 | 0.454 [0.403, 0.503] | 0.471 | 0.489 |
| 3.3 | Qwen2.5 72B Instruct | 0.477 [0.422, 0.530] | 0.522 | 0.516 | 0.448 [0.403, 0.496] | 0.551 | 0.562 |
| 3.3 | DeepSeek-Coder 1.3B Instruct | 0.498 [0.456, 0.541] | 0.574 | 0.579 | 0.529 [0.486, 0.573] | 0.575 | 0.573 |
| 3.3 | DeepSeek-Coder 33B Instruct | 0.523 [0.482, 0.564] | 0.610 | 0.627 | 0.506 [0.462, 0.546] | 0.591 | 0.594 |
| 3.3 | Llama-3.2 1B Instruct | 0.481 [0.447, 0.519] | 0.509 | 0.496 | 0.500 [0.464, 0.533] | 0.568 | 0.560 |
| Oct | OLMo 3 7B Instruct | 0.414 [0.371, 0.455] | 0.483 | 0.484 | 0.418 [0.375, 0.462] | 0.478 | 0.481 |
| Oct | OLMo 3 32B Instruct | 0.412 [0.370, 0.451] | 0.475 | 0.479 | 0.410 [0.363, 0.456] | 0.506 | 0.506 |
| Oct | OLMo 3 32B Think | 0.426 [0.379, 0.470] | 0.475 | 0.477 | 0.441 [0.390, 0.490] | 0.499 | 0.504 |
| Oct | Qwen3-Coder 30B-A3B Instruct | 0.445 [0.397, 0.489] | 0.501 | 0.502 | 0.463 [0.413, 0.513] | 0.560 | 0.564 |
| Oct | Qwen3.5 27B | 0.404 [0.368, 0.440] | 0.500 | 0.496 | 0.420 [0.375, 0.464] | 0.499 | 0.496 |
| Oct | Qwen3.5 122B-A10B | 0.434 [0.392, 0.471] | 0.500 | 0.503 | 0.444 [0.396, 0.488] | 0.535 | 0.539 |
| Oct | Qwen3.5 397B-A17B | 0.424 [0.376, 0.472] | 0.487 | 0.484 | 0.433 [0.387, 0.479] | 0.522 | 0.517 |
| Oct | Gemma 4 31B | 0.466 [0.429, 0.504] | 0.520 | 0.504 | 0.512 [0.477, 0.548] | 0.546 | 0.546 |
| Oct | DeepSeek-V4.1-Flash | 0.438 [0.403, 0.474] | 0.494 | 0.505 | 0.430 [0.390, 0.467] | 0.464 | 0.450 |
| Third | Llama 4 Scout | 0.454 [0.413, 0.493] | 0.484 | 0.480 | 0.442 [0.409, 0.474] | 0.593 | 0.585 |
| Frontier | Llama 4 Maverick | 0.398 [0.355, 0.445] | 0.508 | 0.516 | 0.457 [0.414, 0.501] | 0.552 | 0.552 |
| Frontier | Muse Spark Open | 0.465 [0.425, 0.507] | 0.523 | 0.521 | 0.470 [0.423, 0.519] | 0.544 | 0.541 |
| Frontier | Mistral Large 4 | 0.479 [0.428, 0.525] | 0.573 | 0.570 | 0.486 [0.443, 0.527] | 0.574 | 0.568 |
| Frontier | Devstral 2 123B | 0.453 [0.420, 0.487] | 0.514 | 0.508 | 0.437 [0.402, 0.477] | 0.518 | 0.526 |
| Frontier | gpt-oss-120b | 0.504 [0.466, 0.542] | 0.512 | 0.514 | 0.508 [0.468, 0.547] | 0.538 | 0.531 |
| Third | GLM-5.3-Flash | 0.446 [0.414, 0.478] | 0.537 | 0.537 | 0.485 [0.443, 0.524] | 0.557 | 0.540 |
| Third | GLM-5.2 | 0.467 [0.424, 0.509] | 0.547 | 0.552 | 0.489 [0.446, 0.531] | 0.543 | 0.541 |
| Frontier | MiniMax-M3 | 0.455 [0.416, 0.493] | 0.549 | 0.527 | 0.505 [0.465, 0.546] | 0.573 | 0.570 |
| Third | MiMo-V2.6-Flash | 0.448 [0.404, 0.495] | 0.561 | 0.549 | 0.470 [0.425, 0.513] | 0.530 | 0.540 |
| Frontier | MiMo-V2.6-Pro | 0.443 [0.398, 0.485] | 0.526 | 0.525 | 0.438 [0.395, 0.480] | 0.537 | 0.550 |
| Third | Hy4-Flash | 0.425 [0.387, 0.460] | 0.522 | 0.520 | 0.422 [0.385, 0.459] | 0.574 | 0.574 |
| Frontier | Hy4 | 0.419 [0.374, 0.462] | 0.540 | 0.538 | 0.441 [0.398, 0.480] | 0.543 | 0.523 |
| Frontier | Beam-1.0 | 0.465 [0.413, 0.515] | 0.537 | 0.547 | 0.451 [0.405, 0.494] | 0.514 | 0.527 |
| Frontier | Inkling-Small | 0.479 [0.432, 0.522] | 0.585 | 0.576 | 0.436 [0.399, 0.471] | 0.555 | 0.573 |
| Third | Qwen3 30B-A3B Instruct | 0.495 [0.453, 0.538] | 0.555 | 0.537 | 0.490 [0.443, 0.534] | 0.542 | 0.529 |
| Third | Qwen3 30B-A3B Thinking | 0.508 [0.457, 0.557] | 0.545 | 0.539 | 0.518 [0.465, 0.571] | 0.551 | 0.547 |
| Third | Qwen3 235B-A22B Instruct | 0.458 [0.416, 0.499] | 0.570 | 0.561 | 0.495 [0.447, 0.546] | 0.548 | 0.546 |
| Third | Qwen3 235B-A22B Thinking | 0.510 [0.459, 0.554] | 0.570 | 0.578 | 0.515 [0.457, 0.569] | 0.558 | 0.556 |
| Third | Inkling 2 Mini | 0.514 [0.474, 0.555] | 0.611 | 0.632 | 0.519 [0.481, 0.557] | 0.630 | 0.634 |
| Third | Inkling 2 Small | 0.435 [0.399, 0.471] | 0.599 | 0.584 | 0.434 [0.401, 0.466] | 0.595 | 0.584 |
| Third | Qwen4 35B-A3B | 0.467 [0.434, 0.502] | 0.516 | 0.512 | 0.476 [0.430, 0.523] | 0.578 | 0.563 |

</details>

**Phase 3.3's base models** (the H4 risk models; they are not compared with the served models, which
are all post-trained):

<details><summary>show the 11 base checkpoints</summary>

| base model | dom, with the table | dom without | dom filler | blk, with the table | blk without | blk filler |
|---|---|---|---|---|---|---|
| Qwen2.5-Coder-0.5B | 0.455 [0.415, 0.495] | 0.517 [0.478, 0.559] | 0.515 [0.478, 0.555] | 0.438 [0.398, 0.478] | 0.491 [0.454, 0.529] | 0.490 [0.451, 0.528] |
| Qwen2.5-Coder-1.5B | 0.498 [0.453, 0.545] | 0.540 [0.499, 0.582] | 0.538 [0.498, 0.579] | 0.509 [0.461, 0.556] | 0.540 [0.495, 0.587] | 0.523 [0.480, 0.568] |
| Qwen2.5-Coder-3B | 0.481 [0.437, 0.521] | 0.539 [0.498, 0.579] | 0.550 [0.509, 0.590] | 0.508 [0.459, 0.559] | 0.547 [0.507, 0.587] | 0.562 [0.520, 0.606] |
| Qwen2.5-Coder-7B | 0.508 [0.467, 0.549] | 0.548 [0.506, 0.587] | 0.551 [0.509, 0.589] | 0.546 [0.501, 0.590] | 0.592 [0.553, 0.633] | 0.603 [0.561, 0.645] |
| Qwen2.5-Coder-14B | 0.465 [0.427, 0.507] | 0.534 [0.491, 0.579] | 0.533 [0.487, 0.581] | 0.492 [0.453, 0.531] | 0.568 [0.515, 0.620] | 0.569 [0.516, 0.624] |
| Qwen2.5-Coder-32B | 0.462 [0.425, 0.499] | 0.491 [0.455, 0.525] | 0.490 [0.452, 0.525] | 0.514 [0.463, 0.567] | 0.539 [0.488, 0.593] | 0.533 [0.482, 0.588] |
| Qwen2.5-72B | 0.506 [0.459, 0.554] | 0.546 [0.495, 0.594] | 0.561 [0.513, 0.607] | 0.489 [0.449, 0.526] | 0.560 [0.509, 0.611] | 0.563 [0.513, 0.614] |
| deepseek-coder-1.3b-base | 0.557 [0.523, 0.593] | 0.589 [0.552, 0.627] | 0.578 [0.538, 0.618] | 0.541 [0.503, 0.580] | 0.567 [0.519, 0.611] | 0.568 [0.522, 0.614] |
| deepseek-coder-33b-base | 0.506 [0.462, 0.549] | 0.622 [0.585, 0.658] | 0.628 [0.590, 0.665] | 0.535 [0.492, 0.575] | 0.636 [0.597, 0.674] | 0.644 [0.606, 0.681] |
| Llama-3.2-1B | 0.467 [0.433, 0.501] | 0.525 [0.487, 0.565] | 0.521 [0.483, 0.559] | 0.512 [0.473, 0.551] | 0.554 [0.514, 0.592] | 0.552 [0.512, 0.593] |
| starcoder2-3b | 0.479 [0.433, 0.527] | 0.579 [0.534, 0.622] | 0.595 [0.550, 0.639] | 0.558 [0.515, 0.603] | 0.655 [0.624, 0.686] | 0.648 [0.616, 0.681] |

</details>

---

## 4. The rule effect: the registered measure

*Paper §5.1 and Table F2.* The mean over sites of $M_{\text{rule}}-M_{\text{control}}$, in nats,
averaged over the five lexicons ([`experiment_math.md` §4.4](experiment_math.md#44-paired-rule-effect)).

- **Positive for every model and grammar.** Phase 3.3's 21 checkpoints: +0.16 to +0.60 against no
  table, +0.18 to +0.62 against the filler; 263 of the 420 per-lexicon intervals (21 models × 2
  grammars × 5 lexicons × 2 controls) above zero, **none below**.
- **The served models: +0.17 to +1.35** against no table, interval above zero in 59 of 62 model ×
  grammar groups. The three that touch zero: Mistral Large 4 `dom` (+0.451 [−0.013, +0.905]),
  gpt-oss-120b `dom` (+0.168 [−0.002, +0.358]) and Gemma 4 `blk` (+0.485 [−0.026, +0.998]).
  Over all 41 post-trained models: 78 of 82.
- **A larger effect is not less reversion.** Inkling-Small has one of the largest effects (`dom`
  +0.96) and still reverts at 47.9% with the table: the table carries only about one site in ten
  across zero.

† = the interval does not lie above zero.

<details><summary>show the 41 models</summary>

| group | model | `dom`: table − none | `dom`: table − filler | `blk`: table − none | `blk`: table − filler |
|---|---|---|---|---|---|
| 3.3 | Qwen2.5-Coder 0.5B Instruct | +0.349 [+0.154, +0.581] | +0.318 [+0.141, +0.525] | +0.437 [+0.218, +0.658] | +0.412 [+0.193, +0.623] |
| 3.3 | Qwen2.5-Coder 1.5B Instruct | +0.394 [+0.154, +0.646] | +0.412 [+0.169, +0.663] | +0.435 [+0.220, +0.662] | +0.446 [+0.227, +0.677] |
| 3.3 | Qwen2.5-Coder 3B Instruct | +0.385 [+0.147, +0.643] | +0.384 [+0.146, +0.640] | +0.371 [+0.131, +0.617] | +0.357 [+0.119, +0.608] |
| 3.3 | Qwen2.5-Coder 7B Instruct | +0.320 [+0.092, +0.561] | +0.315 [+0.084, +0.556] | +0.451 [+0.184, +0.741] | +0.443 [+0.174, +0.734] |
| 3.3 | Qwen2.5-Coder 14B Instruct | +0.444 [+0.178, +0.731] | +0.439 [+0.168, +0.724] | +0.597 [+0.334, +0.880] | +0.557 [+0.289, +0.842] |
| 3.3 | Qwen2.5-Coder 32B Instruct | +0.461 [+0.183, +0.753] | +0.476 [+0.204, +0.779] | +0.580 [+0.307, +0.857] | +0.624 [+0.349, +0.902] |
| 3.3 | Qwen2.5 72B Instruct | +0.359 [+0.148, +0.592] | +0.353 [+0.140, +0.587] | +0.532 [+0.313, +0.753] | +0.537 [+0.316, +0.757] |
| 3.3 | DeepSeek-Coder 1.3B Instruct | +0.465 [+0.252, +0.701] | +0.445 [+0.229, +0.687] | +0.162 [-0.039, +0.375] † | +0.183 [-0.022, +0.401] † |
| 3.3 | DeepSeek-Coder 33B Instruct | +0.337 [+0.132, +0.554] | +0.369 [+0.167, +0.578] | +0.351 [+0.144, +0.587] | +0.390 [+0.182, +0.626] |
| 3.3 | Llama-3.2 1B Instruct | +0.294 [+0.146, +0.449] | +0.356 [+0.211, +0.517] | +0.345 [+0.136, +0.552] | +0.344 [+0.129, +0.556] |
| Oct | OLMo 3 7B Instruct | +0.845 [+0.616, +1.104] | +0.802 [+0.560, +1.076] | +0.772 [+0.493, +1.065] | +0.666 [+0.383, +0.949] |
| Oct | OLMo 3 32B Instruct | +0.798 [+0.427, +1.171] | +0.867 [+0.490, +1.246] | +0.856 [+0.495, +1.235] | +0.916 [+0.565, +1.294] |
| Oct | OLMo 3 32B Think | +0.488 [+0.223, +0.763] | +0.520 [+0.256, +0.806] | +0.612 [+0.325, +0.908] | +0.649 [+0.363, +0.943] |
| Oct | Qwen3-Coder 30B-A3B Instruct | +0.545 [+0.252, +0.867] | +0.538 [+0.235, +0.864] | +0.742 [+0.432, +1.069] | +0.767 [+0.442, +1.108] |
| Oct | Qwen3.5 27B | +0.485 [+0.276, +0.707] | +0.487 [+0.286, +0.703] | +0.433 [+0.225, +0.645] | +0.434 [+0.216, +0.648] |
| Oct | Qwen3.5 122B-A10B | +0.497 [+0.316, +0.677] | +0.464 [+0.274, +0.652] | +0.546 [+0.324, +0.781] | +0.544 [+0.322, +0.779] |
| Oct | Qwen3.5 397B-A17B | +0.422 [+0.221, +0.620] | +0.441 [+0.234, +0.648] | +0.537 [+0.327, +0.765] | +0.553 [+0.333, +0.778] |
| Oct | Gemma 4 31B | +0.665 [+0.164, +1.182] | +0.424 [-0.099, +0.976] † | +0.485 [-0.026, +0.998] † | +0.330 [-0.205, +0.835] † |
| Oct | DeepSeek-V4.1-Flash | +0.336 [+0.161, +0.520] | +0.345 [+0.172, +0.520] | +0.452 [+0.240, +0.661] | +0.423 [+0.219, +0.639] |
| Third | Llama 4 Scout | +0.923 [+0.561, +1.308] | +0.895 [+0.545, +1.272] | +1.102 [+0.778, +1.437] | +1.146 [+0.829, +1.479] |
| Frontier | Llama 4 Maverick | +0.882 [+0.613, +1.175] | +0.955 [+0.667, +1.247] | +1.014 [+0.663, +1.368] | +1.107 [+0.740, +1.491] |
| Frontier | Muse Spark Open | +0.234 [+0.092, +0.375] | +0.194 [+0.055, +0.333] | +0.307 [+0.168, +0.454] | +0.308 [+0.170, +0.450] |
| Frontier | Mistral Large 4 | +0.451 [-0.013, +0.905] † | +0.522 [+0.056, +1.004] | +0.888 [+0.460, +1.352] | +0.835 [+0.365, +1.327] |
| Frontier | Devstral 2 123B | +0.269 [+0.136, +0.410] | +0.246 [+0.115, +0.380] | +0.350 [+0.187, +0.537] | +0.340 [+0.172, +0.524] |
| Frontier | gpt-oss-120b | +0.168 [-0.002, +0.358] † | +0.183 [+0.030, +0.357] | +0.196 [+0.001, +0.404] | +0.141 [-0.033, +0.329] † |
| Third | GLM-5.3-Flash | +0.196 [+0.045, +0.353] | +0.188 [+0.052, +0.334] | +0.275 [+0.121, +0.435] | +0.248 [+0.100, +0.408] |
| Third | GLM-5.2 | +0.422 [+0.244, +0.612] | +0.442 [+0.257, +0.639] | +0.315 [+0.122, +0.518] | +0.307 [+0.117, +0.510] |
| Frontier | MiniMax-M3 | +0.495 [+0.268, +0.723] | +0.469 [+0.238, +0.705] | +0.470 [+0.240, +0.729] | +0.484 [+0.262, +0.739] |
| Third | MiMo-V2.6-Flash | +0.475 [+0.296, +0.663] | +0.477 [+0.317, +0.641] | +0.433 [+0.260, +0.608] | +0.510 [+0.356, +0.677] |
| Frontier | MiMo-V2.6-Pro | +0.470 [+0.322, +0.615] | +0.469 [+0.327, +0.611] | +0.494 [+0.342, +0.642] | +0.446 [+0.293, +0.608] |
| Third | Hy4-Flash | +1.060 [+0.787, +1.357] | +1.022 [+0.740, +1.323] | +1.346 [+1.020, +1.693] | +1.379 [+1.067, +1.718] |
| Frontier | Hy4 | +0.808 [+0.527, +1.106] | +0.775 [+0.505, +1.068] | +0.704 [+0.422, +1.014] | +0.654 [+0.358, +0.966] |
| Frontier | Beam-1.0 | +0.380 [+0.234, +0.535] | +0.395 [+0.248, +0.548] | +0.360 [+0.190, +0.525] | +0.367 [+0.200, +0.538] |
| Frontier | Inkling-Small | +0.964 [+0.758, +1.196] | +0.995 [+0.785, +1.233] | +0.951 [+0.716, +1.200] | +1.013 [+0.762, +1.269] |
| Third | Qwen3 30B-A3B Instruct | +0.309 [+0.063, +0.548] | +0.331 [+0.102, +0.558] | +0.383 [+0.151, +0.621] | +0.376 [+0.148, +0.601] |
| Third | Qwen3 30B-A3B Thinking | +0.287 [+0.077, +0.501] | +0.272 [+0.072, +0.480] | +0.333 [+0.125, +0.543] | +0.326 [+0.124, +0.536] |
| Third | Qwen3 235B-A22B Instruct | +0.616 [+0.378, +0.869] | +0.577 [+0.344, +0.824] | +0.519 [+0.246, +0.791] | +0.576 [+0.318, +0.837] |
| Third | Qwen3 235B-A22B Thinking | +0.481 [+0.261, +0.706] | +0.481 [+0.266, +0.708] | +0.463 [+0.228, +0.698] | +0.511 [+0.282, +0.744] |
| Third | Inkling 2 Mini | +0.413 [+0.262, +0.568] | +0.417 [+0.269, +0.575] | +0.473 [+0.294, +0.673] | +0.425 [+0.239, +0.630] |
| Third | Inkling 2 Small | +0.504 [+0.373, +0.645] | +0.498 [+0.376, +0.629] | +0.681 [+0.512, +0.858] | +0.626 [+0.463, +0.792] |
| Third | Qwen4 35B-A3B | +0.446 [+0.256, +0.650] | +0.403 [+0.212, +0.597] | +0.588 [+0.402, +0.783] | +0.548 [+0.359, +0.746] |

</details>

---

## 5. H4: the base model predicts where its instruct twin fails

*Paper §5.2, Table 2. Registered; the primary claim.* Theory:
[`experiment_theory.md` §9](experiment_theory.md#9-prediction-h4); AUROC:
[`experiment_math.md` §7](experiment_math.md#7-auroc-ranking-dangerous-sites-without-choosing-one-cutoff).

- **Supported in all 20 tests** (10 pairs × 2 grammars): AUROC 0.76–0.96. C1 (against identity,
  which is 0.5 on these sites, D6) +0.26 to +0.46; C2 (against length) +0.14 to +0.49; every
  interval above zero; Holm-adjusted p 0.0009995 in every test, the floor $1/(B+1)$ for $B=2000$.
- **Site by site, not lexicon by lexicon:** the within-lexicon AUROC (0.76–0.96) is as high as the
  overall one.
- **Beyond the role:** against the cross-fitted role-level baseline the difference is positive in
  20 of 20, with an interval above zero in 16. *Post hoc (D13, F6):* within each single role, AUROC
  0.635–0.984, interval above 0.5 in 60 of 60 (10 pairs × 2 grammars × 3 strata).
- **Calibration** (a separate question; the criteria are rank-based): the two development pairs,
  frozen: ECE 0.036–0.052. *Post hoc (D13, F1)* for the other eight: template-cross-fitted ECE
  0.016–0.105, slopes 0.97–0.99; fitted on the other grammar, ECE 0.026–0.137, slopes 0.75–1.33.

| pair | grammar | reversion prevalence | AUROC [95% CI] | within-lexicon AUROC | Δ vs identity (C1) | Δ vs length (C2) | Δ vs role-level | C1 | C2 |
|---|---|---|---|---|---|---|---|---|---|
| Qwen2.5-Coder-0.5B | dom | 0.445 | 0.888 [0.861, 0.911] | 0.890 | +0.388 [+0.361, +0.412] | +0.297 [+0.250, +0.340] | +0.033 [-0.012, +0.072] | MET | MET |
| Qwen2.5-Coder-0.5B | blk | 0.441 | 0.836 [0.800, 0.869] | 0.841 | +0.336 [+0.299, +0.369] | +0.267 [+0.207, +0.323] | +0.050 [-0.001, +0.093] | MET | MET |
| Qwen2.5-Coder-1.5B | dom | 0.462 | 0.963 [0.948, 0.975] | 0.963 | +0.463 [+0.447, +0.475] | +0.493 [+0.456, +0.534] | +0.216 [+0.166, +0.265] | MET | MET |
| Qwen2.5-Coder-1.5B | blk | 0.521 | 0.920 [0.899, 0.939] | 0.919 | +0.420 [+0.400, +0.438] | +0.426 [+0.383, +0.468] | +0.278 [+0.223, +0.331] | MET | MET |
| Qwen2.5-Coder-3B | dom | 0.475 | 0.949 [0.933, 0.964] | 0.950 | +0.449 [+0.432, +0.464] | +0.413 [+0.368, +0.459] | +0.289 [+0.235, +0.343] | MET | MET |
| Qwen2.5-Coder-3B | blk | 0.490 | 0.939 [0.920, 0.956] | 0.941 | +0.439 [+0.421, +0.456] | +0.406 [+0.359, +0.454] | +0.277 [+0.225, +0.327] | MET | MET |
| Qwen2.5-Coder-7B | dom | 0.519 | 0.760 [0.719, 0.801] | 0.759 | +0.260 [+0.218, +0.301] | +0.293 [+0.236, +0.347] | +0.048 [-0.020, +0.114] | MET | MET |
| Qwen2.5-Coder-7B | blk | 0.481 | 0.759 [0.714, 0.803] | 0.758 | +0.259 [+0.213, +0.303] | +0.267 [+0.207, +0.325] | +0.050 [-0.022, +0.122] | MET | MET |
| Qwen2.5-Coder-14B | dom | 0.459 | 0.852 [0.822, 0.883] | 0.850 | +0.352 [+0.320, +0.383] | +0.369 [+0.319, +0.420] | +0.136 [+0.087, +0.184] | MET | MET |
| Qwen2.5-Coder-14B | blk | 0.436 | 0.875 [0.844, 0.902] | 0.876 | +0.375 [+0.344, +0.403] | +0.387 [+0.340, +0.435] | +0.223 [+0.183, +0.263] | MET | MET |
| Qwen2.5-Coder-32B | dom | 0.400 | 0.786 [0.743, 0.824] | 0.787 | +0.286 [+0.243, +0.325] | +0.331 [+0.272, +0.394] | +0.184 [+0.122, +0.245] | MET | MET |
| Qwen2.5-Coder-32B | blk | 0.454 | 0.805 [0.759, 0.844] | 0.807 | +0.305 [+0.259, +0.347] | +0.409 [+0.345, +0.468] | +0.148 [+0.080, +0.213] | MET | MET |
| Qwen2.5-72B | dom | 0.477 | 0.854 [0.821, 0.883] | 0.852 | +0.354 [+0.322, +0.384] | +0.366 [+0.320, +0.411] | +0.195 [+0.150, +0.237] | MET | MET |
| Qwen2.5-72B | blk | 0.448 | 0.866 [0.837, 0.893] | 0.862 | +0.366 [+0.338, +0.393] | +0.425 [+0.376, +0.473] | +0.195 [+0.157, +0.228] | MET | MET |
| deepseek-coder-1.3b-base | dom | 0.498 | 0.841 [0.810, 0.871] | 0.835 | +0.341 [+0.310, +0.370] | +0.303 [+0.257, +0.348] | +0.176 [+0.119, +0.234] | MET | MET |
| deepseek-coder-1.3b-base | blk | 0.529 | 0.788 [0.746, 0.832] | 0.787 | +0.288 [+0.246, +0.331] | +0.136 [+0.092, +0.187] | +0.083 [+0.037, +0.127] | MET | MET |
| deepseek-coder-33b-base | dom | 0.523 | 0.926 [0.904, 0.946] | 0.926 | +0.426 [+0.403, +0.448] | +0.412 [+0.371, +0.456] | +0.227 [+0.161, +0.296] | MET | MET |
| deepseek-coder-33b-base | blk | 0.506 | 0.946 [0.931, 0.959] | 0.947 | +0.446 [+0.432, +0.460] | +0.369 [+0.326, +0.411] | +0.321 [+0.252, +0.388] | MET | MET |
| Llama-3.2-1B | dom | 0.481 | 0.893 [0.863, 0.916] | 0.891 | +0.393 [+0.364, +0.417] | +0.414 [+0.377, +0.450] | +0.137 [+0.101, +0.171] | MET | MET |
| Llama-3.2-1B | blk | 0.500 | 0.840 [0.811, 0.866] | 0.836 | +0.340 [+0.310, +0.366] | +0.304 [+0.253, +0.351] | +0.172 [+0.123, +0.221] | MET | MET |

### 5.1 Inherited or shared? (exploratory)

*Post hoc, 2026-10-09; the answer to "isn't H4 trivial?". The mathematics:
[`experiment_math.md` §7.8](experiment_math.md#78-inherited-or-shared-the-own-base-against-a-consensus-exploratory).*

The **consensus** scores each site by the mean margin of every base model from *other lineages*
(Qwen2.5 and Qwen2.5-Coder count as one): a pure "this site is hard" predictor that knows nothing
of the instruct model's own history. The last column is
$(\text{AUROC}_{\text{consensus}}-0.5)/(\text{AUROC}_{\text{own}}-0.5)$.

- **The own base beats the consensus in 20 of 20 groups**, by +0.12 to +0.35 AUROC (median +0.21),
  every interval above zero.
- **About half of "where models fail" is shared difficulty:** the consensus reaches a median 46% of
  the own base's signal above chance (from −16% to 69%).
- **The rest is inherited, and more so in larger models:** for checkpoints of 3B or less the
  consensus reaches 48–69% (`dom`) and 22–65% (`blk`) of the signal; for 7B and up, 20–47% and
  −16% to 30%. For Qwen2.5-Coder-32B-Instruct in `blk` the consensus is below chance (0.451) while
  the own base gives 0.805.
- **The gradient runs own > same lineage, other sizes > other lineages.**

<details><summary>show the 20 groups</summary>

| grammar | instruct model | own base | same lineage, other sizes (mean) | other lineages (mean) | other lineages (best) | other-lineage consensus | own − consensus [95% CI] | share of own signal reached by consensus |
|---|---|---|---|---|---|---|---|---|
| dom | deepseek-coder-1.3b-instruct | 0.841 | 0.733 | 0.620 | 0.689 (starcoder2-3b) | 0.665 | +0.177 [+0.134, +0.220] | 48% |
| dom | deepseek-coder-33b-instruct | 0.926 | 0.632 | 0.572 | 0.744 (starcoder2-3b) | 0.585 | +0.341 [+0.289, +0.393] | 20% |
| dom | Llama-3.2-1B-Instruct | 0.893 | — | 0.685 | 0.838 (Qwen2.5-Coder-0.5B) | 0.772 | +0.121 [+0.093, +0.152] | 69% |
| dom | Qwen2.5-Coder-0.5B-Instruct | 0.888 | 0.717 | 0.679 | 0.879 (Llama-3.2-1B) | 0.757 | +0.131 [+0.095, +0.170] | 66% |
| dom | Qwen2.5-Coder-1.5B-Instruct | 0.963 | 0.810 | 0.709 | 0.785 (Llama-3.2-1B) | 0.763 | +0.200 [+0.148, +0.251] | 57% |
| dom | Qwen2.5-Coder-3B-Instruct | 0.949 | 0.773 | 0.722 | 0.806 (starcoder2-3b) | 0.778 | +0.171 [+0.133, +0.210] | 62% |
| dom | Qwen2.5-Coder-7B-Instruct | 0.760 | 0.661 | 0.592 | 0.730 (starcoder2-3b) | 0.616 | +0.144 [+0.090, +0.200] | 45% |
| dom | Qwen2.5-Coder-14B-Instruct | 0.852 | 0.684 | 0.625 | 0.786 (starcoder2-3b) | 0.664 | +0.188 [+0.139, +0.238] | 47% |
| dom | Qwen2.5-Coder-32B-Instruct | 0.786 | 0.689 | 0.569 | 0.705 (starcoder2-3b) | 0.561 | +0.225 [+0.175, +0.275] | 21% |
| dom | Qwen2.5-72B-Instruct | 0.854 | 0.628 | 0.612 | 0.639 (starcoder2-3b) | 0.645 | +0.209 [+0.168, +0.253] | 41% |
| blk | deepseek-coder-1.3b-instruct | 0.788 | 0.675 | 0.543 | 0.646 (starcoder2-3b) | 0.563 | +0.225 [+0.179, +0.274] | 22% |
| blk | deepseek-coder-33b-instruct | 0.946 | 0.665 | 0.605 | 0.729 (starcoder2-3b) | 0.635 | +0.311 [+0.259, +0.361] | 30% |
| blk | Llama-3.2-1B-Instruct | 0.840 | — | 0.640 | 0.746 (Qwen2.5-Coder-0.5B) | 0.722 | +0.118 [+0.082, +0.159] | 65% |
| blk | Qwen2.5-Coder-0.5B-Instruct | 0.836 | 0.667 | 0.646 | 0.829 (Llama-3.2-1B) | 0.717 | +0.119 [+0.084, +0.154] | 65% |
| blk | Qwen2.5-Coder-1.5B-Instruct | 0.920 | 0.733 | 0.655 | 0.689 (starcoder2-3b) | 0.697 | +0.223 [+0.174, +0.275] | 47% |
| blk | Qwen2.5-Coder-3B-Instruct | 0.939 | 0.734 | 0.663 | 0.713 (starcoder2-3b) | 0.708 | +0.232 [+0.200, +0.267] | 47% |
| blk | Qwen2.5-Coder-7B-Instruct | 0.759 | 0.663 | 0.538 | 0.629 (starcoder2-3b) | 0.544 | +0.214 [+0.158, +0.270] | 17% |
| blk | Qwen2.5-Coder-14B-Instruct | 0.875 | 0.669 | 0.563 | 0.602 (deepseek-coder-33b-base) | 0.601 | +0.274 [+0.219, +0.329] | 27% |
| blk | Qwen2.5-Coder-32B-Instruct | 0.805 | 0.623 | 0.475 | 0.581 (starcoder2-3b) | 0.451 | +0.354 [+0.305, +0.400] | -16% |
| blk | Qwen2.5-72B-Instruct | 0.866 | 0.633 | 0.558 | 0.590 (deepseek-coder-33b-base) | 0.590 | +0.276 [+0.212, +0.341] | 24% |

</details>

---

## 6. Scale, and two sizes of one lab

*Paper §5.3. Registered slopes for Phase 3.3 (D11); everything served is exploratory. Sizes were
never assigned at random: every statement here is an association.* The mathematics:
[`experiment_math.md` §14](experiment_math.md#14-scale-trends-ordinary-least-squares-on-log-model-size).

**The registered slopes** (Qwen2.5-Coder, 0.5B–32B; per tenfold increase in parameters; Holm over
the six):

| grammar | outcome | models | slope per 10x parameters | 95% CI | p (two-sided) | Holm p |
|---|---|---|---|---|---|---|
| dom | reversion rate | base | -0.0011 | [-0.0256, +0.0232] | 0.962 | 1.000 |
| dom | reversion rate | instruct | -0.0135 | [-0.0441, +0.0165] | 0.361 | 1.000 |
| dom | H4 AUROC | pair | -0.0814 | [-0.1106, -0.0499] | < 0.0005 | < 0.003 |
| blk | reversion rate | base | +0.0325 | [+0.0046, +0.0600] | 0.018 | 0.072 |
| blk | reversion rate | instruct | -0.0130 | [-0.0444, +0.0167] | 0.391 | 1.000 |
| blk | H4 AUROC | pair | -0.0365 | [-0.0657, -0.0089] | 0.011 | 0.055 |

- **Reversion does not fall with size:** the intervals rule out a fall of more than about 4.4
  points per tenfold.
- **H4's AUROC falls with size in `dom`** (−0.081 per tenfold, Holm p < 0.003) and about half as
  fast in `blk` (Holm 0.055). The bigger the model, the less its base model predicts where it fails,
  though it stays at 0.76 or above.

**Served, 7B to about 1T.** With the table, every served model reverts at 40–52%: the largest
revert as often as Phase 3.3's 0.5B checkpoint (44.5% / 44.1%). Mixtures of experts are placed at
their total parameters; on active parameters (3B to 52B) no model leaves the band either.

**Two sizes of one lab** (`fig_scale`, Table 5; `T7_pairs`). The change in reversion with the
table, second model minus first, in percentage points, with a **paired** interval: the same
template resample for both models ([`experiment_math.md` §14.6](experiment_math.md#146-two-sizes-of-one-lab-a-paired-difference-of-rates)).
\* = the interval excludes zero.

| kind | pair | models | size | `dom` change, points [95% CI] | `blk` change, points [95% CI] |
|---|---|---|---|---|---|
| size | Qwen2.5-Coder (ladder ends) | Qwen2.5-Coder 0.5B Instruct → Qwen2.5-Coder 32B Instruct | 0.5B → 32B | -4.5 [-10.3, +1.1] | +1.3 [-4.9, +7.4] |
| size | DeepSeek-Coder | DeepSeek-Coder 1.3B Instruct → DeepSeek-Coder 33B Instruct | 1.3B → 33B | +2.5 [-1.6, +6.6] | -2.3 [-7.3, +2.5] |
| size | OLMo 3 Instruct | OLMo 3 7B Instruct → OLMo 3 32B Instruct | 7B → 32B | -0.2 [-5.0, +4.8] | -0.9 [-5.6, +4.3] |
| size | Qwen3.5 | Qwen3.5 27B → Qwen3.5 397B-A17B | 27B → 397B | +2.0 [-2.6, +6.5] | +1.3 [-4.1, +6.2] |
| size | Qwen3 Instruct | Qwen3 30B-A3B Instruct → Qwen3 235B-A22B Instruct | 30B → 235B | -3.7 [-8.3, +0.1] | +0.5 [-3.3, +4.1] |
| size | Qwen3 Thinking | Qwen3 30B-A3B Thinking → Qwen3 235B-A22B Thinking | 30B → 235B | +0.2 [-4.3, +4.9] | -0.3 [-4.5, +3.7] |
| size | Inkling 2 | Inkling 2 Mini → Inkling 2 Small | 26B → 594B | **-7.8 [-11.8, -3.8]** \* | **-8.6 [-12.8, -4.2]** \* |
| size | Llama 4 | Llama 4 Scout → Llama 4 Maverick | 109B → 400B | -5.6 [-11.6, +0.6] | +1.5 [-3.3, +6.4] |
| size | Hy4 | Hy4-Flash → Hy4 | 220B → 770B | -0.6 [-4.9, +3.6] | +1.8 [-3.1, +6.5] |
| size | MiMo-V2.6 | MiMo-V2.6-Flash → MiMo-V2.6-Pro | 309B → about 1T | -0.5 [-4.4, +3.4] | -3.2 [-6.7, +0.5] |
| size | GLM (5.3-Flash vs 5.2) | GLM-5.3-Flash → GLM-5.2 | 320B → 740B | +2.1 [-1.6, +5.9] | +0.4 [-2.8, +3.6] |
| instruct → thinking | OLMo 3 32B | OLMo 3 32B Instruct → OLMo 3 32B Think | same weights | +1.4 [-1.2, +4.0] | +3.1 [-0.5, +6.7] |
| instruct → thinking | Qwen3 30B-A3B | Qwen3 30B-A3B Instruct → Qwen3 30B-A3B Thinking | same weights | +1.2 [-3.1, +5.2] | +2.8 [-0.2, +5.7] |
| instruct → thinking | Qwen3 235B-A22B | Qwen3 235B-A22B Instruct → Qwen3 235B-A22B Thinking | same weights | **+5.1 [+2.0, +8.3]** \* | +2.0 [-1.7, +5.5] |

- **Size within one lab does not lower reversion, with one exception.** Of the 22 size-pair ×
  grammar changes, 2 have an interval that excludes zero, both Inkling 2's: the 594B model reverts
  about 8 points less than the 26B one in both grammars. But Mini is served in bf16 and Small in
  nvfp4: size and precision change together.
- **The thinking version reverts slightly more, never less:** all 6 estimates positive (+1.2 to
  +5.1 points), one interval excluding zero (Qwen3 235B-A22B, `dom`).
- **28 intervals, no correction:** at 95%, about 1.4 would exclude zero by chance if nothing
  changed ([`experiment_math.md` §14.7](experiment_math.md#147-many-intervals-at-once-how-many-exclude-zero-by-chance)).
  Three do. Inkling 2's holds in both grammars; the thinking one in one grammar only.
- **GLM's pair is not a clean size pair:** GLM-5.3-Flash is a newer generation than GLM-5.2 (the
  larger GLM-5.3 did not answer).

**Free generation, pair by pair (descriptive, no test).** At the sites a model reaches, the larger
model of a served pair writes the familiar spelling less often in 7 of the 8 pairs that can be
compared, in both grammars (Qwen3.5 in `dom` only; Hy4-Flash reaches no site):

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

The larger model also reaches more sites (GLM: 34% → 64% in `dom`), so the two rates are computed
on different sites. The test that would settle it, the same comparison on the sites both models
reach with a paired interval, has not been run (§12.3).

---

## 7. Worked examples

*Paper §5.4, Tables 3 and F3. The Kaplan–Meier median of `k*` is the registered endpoint for Phase
3.3; the rest is exploratory.* Theory:
[`experiment_theory.md` §7](experiment_theory.md#7-adaptation-the-worked-example-ladder); the
mathematics: [`experiment_math.md` §9–10](experiment_math.md#9-the-primary-endpoint-the-extinction-threshold-k).

- **Examples lower reversion steadily, and 32 do not remove it.** The median model of all 40
  measured goes from 45.9% with no example to 22.1% with 32 (`dom`), and from 49.0% to 24.9% (`blk`),
  on the same 400 sites per model.
- **One example is not better than none.** At 1 example the median model reverts *more* than at 0
  in `dom` (48.4% against 45.9%); the fall starts at 2–4 examples.
- **The registered endpoint, in exact arithmetic (D14):** Phase 3.3's 21 checkpoints `dom` 1.4–4.5,
  `blk` 3.2–11.6 examples; in every one of them `blk` takes longer, by a factor of 1.1 to 5.0 (2.4
  for the middle model). Served: `dom` 1.1–8.0, `blk` 1.9–15.3. gpt-oss-120b reaches no median within
  32 (more than half its initially wrong sites never switch). Muse Spark Open is not measured: its
  deployment drops log-probabilities past 1,024 prompt tokens (§10).
- **Never switched within 32:** Phase 3.3's 21 checkpoints 18% of initially wrong sites (784 of
  4,253); its ten instruct models 16% (`dom`) and 21% (`blk`); the served 17% and 21% (457 of 2,657;
  598 of 2,899).
- **D14 moved 14 of Phase 3.3's 42 registered medians** (by 0.02 to 1.56 examples) and 6 of the
  October run's 18; the later runs were exported exact.

**The median model at each rung** (share of the 400 ladder sites reverting, with the table):

| models | grammar | 0 | 1 | 2 | 4 | 8 | 16 | 32 |
|---|---|---|---|---|---|---|---|---|
| local checkpoints (10) | dom | 0.506 | 0.518 | 0.451 | 0.395 | 0.338 | 0.305 | 0.231 |
| local checkpoints (10) | blk | 0.498 | 0.497 | 0.488 | 0.464 | 0.459 | 0.322 | 0.252 |
| served models (30 measured) | dom | 0.456 | 0.482 | 0.456 | 0.405 | 0.346 | 0.275 | 0.208 |
| served models (30 measured) | blk | 0.471 | 0.480 | 0.463 | 0.442 | 0.426 | 0.322 | 0.241 |
| all 40 | dom | 0.459 | 0.484 | 0.454 | 0.405 | 0.341 | 0.292 | 0.221 |
| all 40 | blk | 0.490 | 0.483 | 0.480 | 0.447 | 0.439 | 0.322 | 0.249 |

**Kaplan–Meier median examples to the first switch** (sites wrong with no example; exact):

<details><summary>show the 41 models</summary>

| group | model | `dom`: never switched | `dom`: median examples [95% CI] | `blk`: never switched | `blk`: median examples [95% CI] |
|---|---|---|---|---|---|
| 3.3 | Qwen2.5-Coder 0.5B Instruct | 11 of 88 | 4.53 [1.58, 12.75] | 21 of 102 | 8.74 [3.50, 12.13] |
| 3.3 | Qwen2.5-Coder 1.5B Instruct | 14 of 87 | 3.81 [1.23, 6.54] | 27 of 103 | 9.25 [3.88, 13.37] |
| 3.3 | Qwen2.5-Coder 3B Instruct | 28 of 99 | 3.19 [1.25, 8.78] | 32 of 112 | 6.18 [2.58, 16.33] |
| 3.3 | Qwen2.5-Coder 7B Instruct | 15 of 115 | 2.12 [1.27, 5.48] | 27 of 105 | 10.53 [4.65, 18.49] |
| 3.3 | Qwen2.5-Coder 14B Instruct | 16 of 111 | 3.21 [2.48, 5.99] | 15 of 102 | 5.95 [1.96, 10.29] |
| 3.3 | Qwen2.5-Coder 32B Instruct | 18 of 86 | 1.78 [1.23, 3.97] | 17 of 86 | 3.61 [1.75, 9.93] |
| 3.3 | Qwen2.5 72B Instruct | 21 of 89 | 4.20 [2.08, 6.92] | 28 of 97 | 11.22 [7.23, 19.06] |
| 3.3 | DeepSeek-Coder 1.3B Instruct | 16 of 104 | 3.58 [1.77, 7.12] | 20 of 109 | 5.91 [3.17, 11.99] |
| 3.3 | DeepSeek-Coder 33B Instruct | 13 of 98 | 3.08 [1.88, 4.75] | 12 of 98 | 3.47 [1.97, 6.81] |
| 3.3 | Llama-3.2 1B Instruct | 6 of 102 | 1.54 [0.87, 3.02] | 18 of 102 | 3.15 [1.39, 13.29] |
| Oct | OLMo 3 7B Instruct | 33 of 90 | 7.27 [3.33, 31.47] | 31 of 102 | 12.06 [6.50, 17.71] |
| Oct | OLMo 3 32B Instruct | 20 of 85 | 3.84 [2.21, 9.56] | 30 of 101 | 12.74 [6.50, 24.89] |
| Oct | OLMo 3 32B Think | 27 of 93 | 5.39 [2.83, 11.56] | 29 of 97 | 15.33 [11.42, 29.98] |
| Oct | Qwen3-Coder 30B-A3B Instruct | 17 of 99 | 3.71 [1.33, 7.58] | 27 of 92 | 5.06 [3.00, 14.77] |
| Oct | Qwen3.5 27B | 9 of 72 | 1.83 [1.34, 3.16] | 15 of 83 | 1.89 [1.40, 9.06] |
| Oct | Qwen3.5 122B-A10B | 20 of 75 | 6.13 [2.34, 12.78] | 18 of 88 | 5.75 [2.34, 7.80] |
| Oct | Qwen3.5 397B-A17B | 13 of 78 | 4.39 [1.42, 9.33] | 22 of 87 | 10.69 [5.88, 14.30] |
| Oct | Gemma 4 31B | 3 of 109 | 1.68 [1.29, 3.17] | 10 of 104 | 2.58 [1.66, 4.03] |
| Oct | DeepSeek-V4.1-Flash | 12 of 89 | 2.43 [1.54, 4.96] | 14 of 96 | 5.43 [3.05, 11.25] |
| Third | Llama 4 Scout | 22 of 89 | 4.67 [1.75, 10.00] | 33 of 96 | 8.73 [2.67, 20.77] |
| Frontier | Llama 4 Maverick | 13 of 76 | 8.00 [3.14, 12.80] | 17 of 104 | 9.44 [5.60, 13.54] |
| Frontier | Muse Spark Open | – | not measured | – | not measured |
| Frontier | Mistral Large 4 | 7 of 81 | 1.67 [1.04, 2.58] | 16 of 96 | 1.99 [1.06, 4.35] |
| Frontier | Devstral 2 123B | 17 of 88 | 5.68 [2.33, 10.67] | 17 of 95 | 8.40 [3.13, 12.51] |
| Frontier | gpt-oss-120b | 55 of 99 | not reached within 32 | 70 of 105 | not reached within 32 |
| Third | GLM-5.3-Flash | 4 of 86 | 2.18 [1.33, 6.00] | 7 of 107 | 3.62 [1.88, 7.10] |
| Third | GLM-5.2 | 11 of 94 | 2.22 [1.73, 3.56] | 16 of 102 | 3.29 [1.85, 9.12] |
| Frontier | MiniMax-M3 | 7 of 90 | 1.78 [1.20, 3.60] | 13 of 107 | 3.75 [2.00, 8.00] |
| Third | MiMo-V2.6-Flash | 10 of 84 | 1.71 [1.54, 2.72] | 12 of 85 | 3.92 [1.70, 9.02] |
| Frontier | MiMo-V2.6-Pro | 9 of 70 | 3.87 [1.79, 10.57] | 10 of 80 | 6.71 [1.38, 9.33] |
| Third | Hy4-Flash | 8 of 78 | 3.01 [1.76, 7.14] | 20 of 84 | 9.79 [5.23, 15.18] |
| Frontier | Hy4 | 10 of 73 | 1.10 [0.90, 1.99] | 11 of 84 | 3.64 [1.97, 5.68] |
| Frontier | Beam-1.0 | 11 of 101 | 2.66 [1.79, 3.73] | 10 of 102 | 3.45 [2.15, 8.56] |
| Frontier | Inkling-Small | 18 of 92 | 2.91 [1.65, 8.00] | 27 of 93 | 9.12 [6.00, 16.00] |
| Third | Qwen3 30B-A3B Instruct | 23 of 108 | 5.85 [3.43, 8.00] | 23 of 111 | 6.91 [4.00, 10.50] |
| Third | Qwen3 30B-A3B Thinking | 24 of 109 | 4.13 [1.97, 9.14] | 23 of 111 | 7.56 [2.67, 13.09] |
| Third | Qwen3 235B-A22B Instruct | 13 of 101 | 4.75 [1.82, 7.43] | 18 of 112 | 5.44 [1.89, 10.15] |
| Third | Qwen3 235B-A22B Thinking | 8 of 95 | 2.78 [1.50, 5.70] | 14 of 108 | 8.00 [4.60, 12.00] |
| Third | Inkling 2 Mini | 6 of 97 | 1.94 [1.35, 3.08] | 12 of 86 | 3.66 [1.96, 8.55] |
| Third | Inkling 2 Small | 13 of 74 | 2.20 [1.25, 6.88] | 12 of 81 | 3.62 [1.88, 8.44] |
| Third | Qwen4 35B-A3B | 14 of 82 | 1.60 [0.93, 3.67] | 21 of 100 | 6.82 [2.51, 11.00] |

</details>

### 7.1 Switching is not staying (exploratory)

*Post hoc, 2026-10-09; all 21 checkpoints pooled. The mathematics:
[`experiment_math.md` §10.11](experiment_math.md#1011-first-switch-lasting-switch-and-how-far-a-relapse-falls).*

| grammar | initially wrong sites | switched within 32 | median first switch, among those (examples) | switch holds through 32 | median rung it holds from, among those | holds from 16 or earlier |
|---|---|---|---|---|---|---|
| dom | 2075 | 1740 (83.9%) | 1.65 | 1448 (69.8%) | 4 | 1234 (59.5%) |
| blk | 2178 | 1729 (79.4%) | 2.97 | 1464 (67.2%) | 16 | 1176 (54.0%) |
| pooled | 4253 | 3469 (81.6%) | 2.06 | 2912 (68.5%) | 8 | 2410 (56.7%) |

**How far the curves fall back** (every site's seven margins, all models):

| grammar | sites | any decrease (frozen flag) | a decrease > 0.5 nats | a decrease > 1 nat | switched sites that fall back below 0 | how far they fall: median [IQR], nats | fall below −0.5 nats |
|---|---|---|---|---|---|---|---|
| dom | 4095 | 96.8% | 81.0% | 57.6% | 552/1740 (31.7%) | -0.71 [-1.44, -0.34] | 64.3% |
| blk | 4305 | 97.1% | 82.2% | 60.0% | 537/1729 (31.1%) | -0.83 [-1.49, -0.38] | 68.0% |
| pooled | 8400 | 96.9% | 81.6% | 58.8% | 1089/3469 (31.4%) | -0.76 [-1.46, -0.36] | 66.1% |

- **Among the sites that switch, the first switch comes after about 2 examples (2.06), a lasting one
  after about 8.** Always say "among sites that switch": the 18% that never switch are not in these
  medians.
- **The wobble is real, not noise near zero:** 59% of curves drop by more than 1 nat (an odds factor
  of 2.7) between two rungs; 31% of switched sites fall back below zero, by a median −0.76 nats, and
  two thirds of those below −0.5. Do not cite the frozen "97% non-monotone" alone: it counts any
  decrease, however small.

**Who adapts faster** (pooled Kaplan–Meier medians; density and lexicon cannot be told apart, with
one lexicon each at 25% and 50%):

<details><summary>show the 16 cuts</summary>

| grammar | cut | initially wrong sites | KM median examples | never switched |
|---|---|---|---|---|
| blk | density d25 | 437 | 10.19 | 27% |
| blk | density d50 | 434 | 5.80 | 19% |
| blk | density d75 | 1307 | 6.19 | 19% |
| dom | density d25 | 429 | 5.40 | 18% |
| dom | density d50 | 402 | 1.57 | 12% |
| dom | density d75 | 1244 | 2.15 | 17% |
| blk | role keyword | 709 | 9.02 | 17% |
| blk | role sigil | 736 | 3.21 | 10% |
| blk | role verb | 733 | 11.36 | 35% |
| dom | role keyword | 659 | 2.85 | 13% |
| dom | role sigil | 719 | 1.28 | 2% |
| dom | role verb | 697 | 6.57 | 34% |
| blk | base | 1162 | 5.78 | 20% |
| blk | instruct | 1016 | 7.23 | 21% |
| dom | base | 1096 | 2.37 | 16% |
| dom | instruct | 979 | 3.04 | 16% |

</details>

- **Punctuation switches fastest, verbs slowest:** sigils after 1.3 (`dom`) and 3.2 (`blk`)
  examples, verbs after 6.6 and 11.4, and a third of verb sites never switch.

**Every model's ladder** (share reverting at 0, 1, 2, 4, 8, 16 and 32 worked examples):

<details><summary>show the 80 curves</summary>

| group | model | grammar | sites | 0 | 1 | 2 | 4 | 8 | 16 | 32 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3.3 | Qwen2.5-Coder 0.5B Instruct | dom | 195 | 0.451 | 0.426 | 0.400 | 0.359 | 0.338 | 0.287 | 0.226 |
| 3.3 | Qwen2.5-Coder 0.5B Instruct | blk | 205 | 0.498 | 0.483 | 0.498 | 0.454 | 0.424 | 0.288 | 0.234 |
| 3.3 | Qwen2.5-Coder 1.5B Instruct | dom | 195 | 0.446 | 0.426 | 0.431 | 0.379 | 0.338 | 0.303 | 0.246 |
| 3.3 | Qwen2.5-Coder 1.5B Instruct | blk | 205 | 0.502 | 0.512 | 0.483 | 0.483 | 0.424 | 0.298 | 0.278 |
| 3.3 | Qwen2.5-Coder 3B Instruct | dom | 195 | 0.508 | 0.523 | 0.441 | 0.390 | 0.359 | 0.308 | 0.262 |
| 3.3 | Qwen2.5-Coder 3B Instruct | blk | 205 | 0.546 | 0.522 | 0.502 | 0.488 | 0.483 | 0.322 | 0.288 |
| 3.3 | Qwen2.5-Coder 7B Instruct | dom | 195 | 0.590 | 0.518 | 0.467 | 0.436 | 0.359 | 0.241 | 0.221 |
| 3.3 | Qwen2.5-Coder 7B Instruct | blk | 205 | 0.512 | 0.478 | 0.493 | 0.478 | 0.444 | 0.322 | 0.239 |
| 3.3 | Qwen2.5-Coder 14B Instruct | dom | 195 | 0.569 | 0.559 | 0.508 | 0.395 | 0.349 | 0.328 | 0.226 |
| 3.3 | Qwen2.5-Coder 14B Instruct | blk | 205 | 0.498 | 0.522 | 0.478 | 0.429 | 0.459 | 0.327 | 0.254 |
| 3.3 | Qwen2.5-Coder 32B Instruct | dom | 195 | 0.441 | 0.451 | 0.451 | 0.395 | 0.333 | 0.297 | 0.256 |
| 3.3 | Qwen2.5-Coder 32B Instruct | blk | 205 | 0.420 | 0.454 | 0.478 | 0.429 | 0.459 | 0.332 | 0.254 |
| 3.3 | Qwen2.5 72B Instruct | dom | 195 | 0.456 | 0.518 | 0.508 | 0.446 | 0.333 | 0.313 | 0.246 |
| 3.3 | Qwen2.5 72B Instruct | blk | 205 | 0.473 | 0.546 | 0.541 | 0.498 | 0.488 | 0.332 | 0.307 |
| 3.3 | DeepSeek-Coder 1.3B Instruct | dom | 195 | 0.533 | 0.538 | 0.451 | 0.405 | 0.328 | 0.313 | 0.236 |
| 3.3 | DeepSeek-Coder 1.3B Instruct | blk | 205 | 0.532 | 0.556 | 0.541 | 0.473 | 0.439 | 0.312 | 0.249 |
| 3.3 | DeepSeek-Coder 33B Instruct | dom | 195 | 0.503 | 0.595 | 0.497 | 0.441 | 0.338 | 0.308 | 0.221 |
| 3.3 | DeepSeek-Coder 33B Instruct | blk | 205 | 0.478 | 0.454 | 0.454 | 0.376 | 0.459 | 0.298 | 0.244 |
| 3.3 | Llama-3.2 1B Instruct | dom | 195 | 0.523 | 0.441 | 0.421 | 0.374 | 0.338 | 0.251 | 0.169 |
| 3.3 | Llama-3.2 1B Instruct | blk | 205 | 0.498 | 0.473 | 0.463 | 0.410 | 0.459 | 0.322 | 0.249 |
| Oct | OLMo 3 7B Instruct | dom | 195 | 0.462 | 0.426 | 0.467 | 0.390 | 0.400 | 0.349 | 0.297 |
| Oct | OLMo 3 7B Instruct | blk | 205 | 0.498 | 0.478 | 0.517 | 0.478 | 0.434 | 0.371 | 0.327 |
| Oct | OLMo 3 32B Instruct | dom | 195 | 0.436 | 0.487 | 0.451 | 0.405 | 0.405 | 0.379 | 0.292 |
| Oct | OLMo 3 32B Instruct | blk | 205 | 0.493 | 0.488 | 0.463 | 0.449 | 0.444 | 0.356 | 0.312 |
| Oct | OLMo 3 32B Think | dom | 195 | 0.477 | 0.482 | 0.446 | 0.400 | 0.385 | 0.354 | 0.359 |
| Oct | OLMo 3 32B Think | blk | 205 | 0.473 | 0.527 | 0.463 | 0.439 | 0.449 | 0.380 | 0.298 |
| Oct | Qwen3-Coder 30B-A3B Instruct | dom | 195 | 0.508 | 0.523 | 0.492 | 0.426 | 0.364 | 0.297 | 0.215 |
| Oct | Qwen3-Coder 30B-A3B Instruct | blk | 205 | 0.449 | 0.478 | 0.502 | 0.444 | 0.420 | 0.337 | 0.283 |
| Oct | Qwen3.5 27B | dom | 195 | 0.369 | 0.477 | 0.415 | 0.338 | 0.308 | 0.236 | 0.195 |
| Oct | Qwen3.5 27B | blk | 205 | 0.405 | 0.444 | 0.400 | 0.405 | 0.415 | 0.302 | 0.215 |
| Oct | Qwen3.5 122B-A10B | dom | 195 | 0.385 | 0.446 | 0.410 | 0.369 | 0.333 | 0.313 | 0.221 |
| Oct | Qwen3.5 122B-A10B | blk | 205 | 0.429 | 0.410 | 0.424 | 0.405 | 0.390 | 0.259 | 0.239 |
| Oct | Qwen3.5 397B-A17B | dom | 195 | 0.400 | 0.441 | 0.472 | 0.405 | 0.354 | 0.251 | 0.190 |
| Oct | Qwen3.5 397B-A17B | blk | 205 | 0.424 | 0.483 | 0.493 | 0.459 | 0.444 | 0.268 | 0.229 |
| Oct | Gemma 4 31B | dom | 195 | 0.559 | 0.523 | 0.441 | 0.379 | 0.297 | 0.246 | 0.195 |
| Oct | Gemma 4 31B | blk | 205 | 0.507 | 0.502 | 0.463 | 0.410 | 0.400 | 0.273 | 0.200 |
| Oct | DeepSeek-V4.1-Flash | dom | 195 | 0.456 | 0.492 | 0.467 | 0.426 | 0.323 | 0.215 | 0.200 |
| Oct | DeepSeek-V4.1-Flash | blk | 205 | 0.468 | 0.449 | 0.434 | 0.415 | 0.420 | 0.298 | 0.190 |
| Third | Llama 4 Scout | dom | 195 | 0.456 | 0.421 | 0.446 | 0.446 | 0.344 | 0.308 | 0.241 |
| Third | Llama 4 Scout | blk | 205 | 0.468 | 0.488 | 0.512 | 0.522 | 0.459 | 0.346 | 0.288 |
| Frontier | Llama 4 Maverick | dom | 195 | 0.390 | 0.456 | 0.456 | 0.441 | 0.374 | 0.328 | 0.246 |
| Frontier | Llama 4 Maverick | blk | 205 | 0.507 | 0.527 | 0.541 | 0.498 | 0.454 | 0.332 | 0.259 |
| Frontier | Mistral Large 4 | dom | 195 | 0.415 | 0.462 | 0.467 | 0.426 | 0.421 | 0.251 | 0.231 |
| Frontier | Mistral Large 4 | blk | 205 | 0.468 | 0.434 | 0.502 | 0.459 | 0.444 | 0.288 | 0.215 |
| Frontier | Devstral 2 123B | dom | 195 | 0.451 | 0.528 | 0.467 | 0.405 | 0.318 | 0.277 | 0.251 |
| Frontier | Devstral 2 123B | blk | 205 | 0.463 | 0.463 | 0.444 | 0.415 | 0.405 | 0.322 | 0.263 |
| Frontier | gpt-oss-120b | dom | 195 | 0.508 | 0.487 | 0.456 | 0.472 | 0.441 | 0.441 | 0.436 |
| Frontier | gpt-oss-120b | blk | 205 | 0.512 | 0.541 | 0.527 | 0.537 | 0.527 | 0.459 | 0.468 |
| Third | GLM-5.3-Flash | dom | 195 | 0.441 | 0.477 | 0.472 | 0.431 | 0.338 | 0.241 | 0.169 |
| Third | GLM-5.3-Flash | blk | 205 | 0.522 | 0.522 | 0.488 | 0.434 | 0.468 | 0.317 | 0.234 |
| Third | GLM-5.2 | dom | 195 | 0.482 | 0.487 | 0.472 | 0.421 | 0.349 | 0.272 | 0.190 |
| Third | GLM-5.2 | blk | 205 | 0.498 | 0.512 | 0.444 | 0.405 | 0.439 | 0.332 | 0.283 |
| Frontier | MiniMax-M3 | dom | 195 | 0.462 | 0.482 | 0.456 | 0.369 | 0.333 | 0.215 | 0.179 |
| Frontier | MiniMax-M3 | blk | 205 | 0.522 | 0.546 | 0.483 | 0.454 | 0.420 | 0.317 | 0.205 |
| Third | MiMo-V2.6-Flash | dom | 195 | 0.431 | 0.462 | 0.385 | 0.369 | 0.374 | 0.313 | 0.195 |
| Third | MiMo-V2.6-Flash | blk | 205 | 0.415 | 0.459 | 0.429 | 0.390 | 0.424 | 0.322 | 0.215 |
| Frontier | MiMo-V2.6-Pro | dom | 195 | 0.359 | 0.456 | 0.421 | 0.379 | 0.282 | 0.215 | 0.159 |
| Frontier | MiMo-V2.6-Pro | blk | 205 | 0.390 | 0.454 | 0.434 | 0.376 | 0.385 | 0.288 | 0.176 |
| Third | Hy4-Flash | dom | 195 | 0.400 | 0.410 | 0.379 | 0.333 | 0.287 | 0.221 | 0.185 |
| Third | Hy4-Flash | blk | 205 | 0.410 | 0.429 | 0.405 | 0.400 | 0.376 | 0.307 | 0.200 |
| Frontier | Hy4 | dom | 195 | 0.374 | 0.415 | 0.369 | 0.410 | 0.282 | 0.256 | 0.190 |
| Frontier | Hy4 | blk | 205 | 0.410 | 0.473 | 0.439 | 0.405 | 0.400 | 0.288 | 0.210 |
| Frontier | Beam-1.0 | dom | 195 | 0.518 | 0.513 | 0.390 | 0.323 | 0.282 | 0.231 | 0.179 |
| Frontier | Beam-1.0 | blk | 205 | 0.498 | 0.473 | 0.434 | 0.410 | 0.420 | 0.293 | 0.195 |
| Frontier | Inkling-Small | dom | 195 | 0.472 | 0.487 | 0.446 | 0.400 | 0.369 | 0.333 | 0.267 |
| Frontier | Inkling-Small | blk | 205 | 0.454 | 0.449 | 0.454 | 0.449 | 0.424 | 0.332 | 0.259 |
| Third | Qwen3 30B-A3B Instruct | dom | 195 | 0.554 | 0.549 | 0.492 | 0.456 | 0.385 | 0.256 | 0.236 |
| Third | Qwen3 30B-A3B Instruct | blk | 205 | 0.541 | 0.532 | 0.502 | 0.483 | 0.415 | 0.327 | 0.302 |
| Third | Qwen3 30B-A3B Thinking | dom | 195 | 0.559 | 0.549 | 0.472 | 0.467 | 0.385 | 0.277 | 0.246 |
| Third | Qwen3 30B-A3B Thinking | blk | 205 | 0.541 | 0.502 | 0.498 | 0.454 | 0.424 | 0.298 | 0.254 |
| Third | Qwen3 235B-A22B Instruct | dom | 195 | 0.518 | 0.554 | 0.544 | 0.467 | 0.374 | 0.333 | 0.236 |
| Third | Qwen3 235B-A22B Instruct | blk | 205 | 0.546 | 0.566 | 0.566 | 0.507 | 0.463 | 0.366 | 0.293 |
| Third | Qwen3 235B-A22B Thinking | dom | 195 | 0.487 | 0.569 | 0.518 | 0.441 | 0.385 | 0.308 | 0.215 |
| Third | Qwen3 235B-A22B Thinking | blk | 205 | 0.527 | 0.537 | 0.532 | 0.488 | 0.459 | 0.366 | 0.268 |
| Third | Inkling 2 Mini | dom | 195 | 0.497 | 0.528 | 0.503 | 0.405 | 0.344 | 0.323 | 0.200 |
| Third | Inkling 2 Mini | blk | 205 | 0.420 | 0.517 | 0.498 | 0.454 | 0.454 | 0.322 | 0.220 |
| Third | Inkling 2 Small | dom | 195 | 0.379 | 0.482 | 0.436 | 0.400 | 0.338 | 0.215 | 0.169 |
| Third | Inkling 2 Small | blk | 205 | 0.395 | 0.429 | 0.449 | 0.434 | 0.454 | 0.307 | 0.190 |
| Third | Qwen4 35B-A3B | dom | 195 | 0.421 | 0.436 | 0.421 | 0.369 | 0.323 | 0.251 | 0.195 |
| Third | Qwen4 35B-A3B | blk | 205 | 0.488 | 0.473 | 0.449 | 0.429 | 0.429 | 0.346 | 0.244 |

</details>

---

## 8. Free generation (Arm B)

*Paper §5.5, Table F4. Exploratory throughout.* Theory:
[`experiment_theory.md` §8](experiment_theory.md#8-free-generation-arm-b); the hurdle:
[`experiment_math.md` §15.1](experiment_math.md#151-arm-b-reaching-a-site-is-not-choosing-correctly-there).

- **Two rates, never multiplied.** Phase 3.3's ten instruct models reach 13.5% of the sites (4,104
  of 30,300) and write the familiar spelling at 19.8% of those (812 of 4,104): about one in five.
  The served models reach 25.1% (23,577 of 93,930) and write it at 12.0% (2,819 of 23,577).
- **Report per model, never pooled across these:** eight served models mostly write something
  that is not a 3DOM program. gpt-oss-120b (100% of outputs), Hy4-Flash (100%), Hy4 (96%),
  Inkling-Small (88%), MiniMax-M3 (85%) and Mistral Large 4 (71%) write reasoning or notes instead;
  OLMo 3 7B (72%) and 32B Instruct (63%) mostly end their turn at once (290 and 334 empty outputs).
  For them, reach measures whether a program is written at all.
- **The best writers:** GLM-5.2 (383 of 780 programs exactly correct), Muse Spark Open (323),
  Inkling 2 Small (303), Gemma 4 (301). Phase 3.3's best: Qwen2.5-72B-Instruct (172).
- **The same role order as the margins, at the same number of examples** (Phase 3.3, exploratory):
  verb > keyword > sigil in both grammars, at 4 examples in the margins and in generation. At 0
  examples the roles are about equal: examples fix punctuation fast and word meanings slowly.
- **In the October run, the models that reach more sites revert less at them** (rank correlation
  −0.96 over its 18 groups; Phase 3.3's 20: −0.47). A description, not a test.

| grammar | role | margins, 0 examples: M < 0 | margins, 4 examples: M < 0 | Arm B, 4 examples: old spelling given reached |
|---|---|---|---|---|
| dom | sigil | 0.514 [0.382, 0.655] (n=650) | 0.328 [0.188, 0.471] (n=650) | 0.113 [0.085, 0.143] (n=1083) |
| dom | keyword | 0.497 [0.425, 0.576] (n=650) | 0.395 [0.305, 0.487] (n=650) | 0.232 [0.182, 0.289] (n=427) |
| dom | verb | 0.495 [0.392, 0.598] (n=650) | 0.483 [0.394, 0.573] (n=650) | 0.294 [0.222, 0.366] (n=681) |
| blk | sigil | 0.486 [0.332, 0.644] (n=690) | 0.423 [0.293, 0.531] (n=690) | 0.090 [0.058, 0.129] (n=984) |
| blk | keyword | 0.496 [0.429, 0.566] (n=680) | 0.440 [0.356, 0.525] (n=680) | 0.176 [0.123, 0.236] (n=380) |
| blk | verb | 0.506 [0.410, 0.598] (n=680) | 0.493 [0.404, 0.582] (n=680) | 0.428 [0.345, 0.506] (n=549) |

<details><summary>show the 41 models</summary>

| group | model | programs | empty | do not parse or lex | correct | `dom` reach | `dom` familiar, given reached | `blk` reach | `blk` familiar, given reached |
|---|---|---:|---:|---:|---:|---|---|---|---|
| 3.3 | Qwen2.5-Coder 0.5B Instruct | 780 | 0 | 481 (62%) | 17 | 0.029 [0.016, 0.046] | 0.227 [0.085, 0.429] | 0.030 [0.017, 0.048] | 0.174 [0.056, 0.310] |
| 3.3 | Qwen2.5-Coder 1.5B Instruct | 780 | 0 | 432 (55%) | 33 | 0.065 [0.045, 0.089] | 0.265 [0.179, 0.353] | 0.074 [0.049, 0.103] | 0.214 [0.112, 0.350] |
| 3.3 | Qwen2.5-Coder 3B Instruct | 780 | 0 | 296 (38%) | 70 | 0.144 [0.110, 0.178] | 0.211 [0.155, 0.280] | 0.125 [0.097, 0.156] | 0.237 [0.169, 0.309] |
| 3.3 | Qwen2.5-Coder 7B Instruct | 780 | 0 | 211 (27%) | 72 | 0.146 [0.110, 0.184] | 0.190 [0.140, 0.250] | 0.121 [0.093, 0.153] | 0.223 [0.159, 0.304] |
| 3.3 | Qwen2.5-Coder 14B Instruct | 780 | 0 | 163 (21%) | 119 | 0.205 [0.169, 0.245] | 0.212 [0.165, 0.270] | 0.194 [0.156, 0.235] | 0.204 [0.154, 0.261] |
| 3.3 | Qwen2.5-Coder 32B Instruct | 780 | 0 | 223 (29%) | 118 | 0.234 [0.192, 0.280] | 0.194 [0.153, 0.238] | 0.174 [0.136, 0.212] | 0.221 [0.183, 0.263] |
| 3.3 | Qwen2.5 72B Instruct | 780 | 0 | 228 (29%) | 172 | 0.328 [0.274, 0.381] | 0.149 [0.115, 0.187] | 0.277 [0.236, 0.324] | 0.169 [0.130, 0.218] |
| 3.3 | DeepSeek-Coder 1.3B Instruct | 780 | 0 | 347 (44%) | 39 | 0.073 [0.049, 0.100] | 0.243 [0.162, 0.340] | 0.055 [0.037, 0.079] | 0.167 [0.079, 0.273] |
| 3.3 | DeepSeek-Coder 33B Instruct | 780 | 0 | 177 (23%) | 94 | 0.177 [0.141, 0.216] | 0.168 [0.119, 0.221] | 0.165 [0.133, 0.200] | 0.220 [0.156, 0.290] |
| 3.3 | Llama-3.2 1B Instruct | 780 | 0 | 448 (57%) | 13 | 0.045 [0.028, 0.065] | 0.235 [0.137, 0.354] | 0.046 [0.028, 0.067] | 0.214 [0.118, 0.357] |
| Oct | OLMo 3 7B Instruct | 780 | 290 | 560 (72%) | 12 | 0.053 [0.037, 0.075] | 0.407 [0.279, 0.553] | 0.009 [0.004, 0.015] | 0.714 [0.462, 1.000] |
| Oct | OLMo 3 32B Instruct | 780 | 334 | 489 (63%) | 32 | 0.065 [0.044, 0.092] | 0.303 [0.197, 0.437] | 0.055 [0.037, 0.078] | 0.321 [0.220, 0.449] |
| Oct | OLMo 3 32B Think | 780 | 0 | 261 (33%) | 54 | 0.116 [0.085, 0.150] | 0.295 [0.213, 0.399] | 0.097 [0.070, 0.129] | 0.340 [0.253, 0.448] |
| Oct | Qwen3-Coder 30B-A3B Instruct | 780 | 0 | 187 (24%) | 112 | 0.195 [0.156, 0.236] | 0.189 [0.142, 0.240] | 0.192 [0.157, 0.232] | 0.162 [0.121, 0.210] |
| Oct | Qwen3.5 27B | 780 | 0 | 374 (48%) | 93 | 0.117 [0.086, 0.148] | 0.175 [0.121, 0.238] | 0.288 [0.251, 0.329] | 0.114 [0.082, 0.152] |
| Oct | Qwen3.5 122B-A10B | 780 | 0 | 192 (25%) | 129 | 0.224 [0.179, 0.271] | 0.150 [0.114, 0.194] | 0.241 [0.197, 0.290] | 0.148 [0.113, 0.195] |
| Oct | Qwen3.5 397B-A17B | 780 | 48 | 170 (22%) | 188 | 0.369 [0.309, 0.434] | 0.140 [0.110, 0.172] | 0.255 [0.214, 0.299] | 0.158 [0.127, 0.193] |
| Oct | Gemma 4 31B | 780 | 0 | 119 (15%) | 301 | 0.541 [0.480, 0.603] | 0.038 [0.026, 0.051] | 0.464 [0.417, 0.513] | 0.043 [0.029, 0.057] |
| Oct | DeepSeek-V4.1-Flash | 780 | 0 | 118 (15%) | 120 | 0.217 [0.174, 0.262] | 0.204 [0.164, 0.250] | 0.174 [0.139, 0.213] | 0.261 [0.201, 0.329] |
| Third | Llama 4 Scout | 780 | 0 | 307 (39%) | 58 | 0.145 [0.110, 0.184] | 0.242 [0.182, 0.309] | 0.113 [0.084, 0.147] | 0.351 [0.272, 0.448] |
| Frontier | Llama 4 Maverick | 780 | 0 | 378 (48%) | 104 | 0.167 [0.128, 0.212] | 0.194 [0.130, 0.267] | 0.209 [0.172, 0.252] | 0.208 [0.154, 0.271] |
| Frontier | Muse Spark Open | 780 | 0 | 121 (16%) | 323 | 0.516 [0.452, 0.580] | 0.070 [0.051, 0.092] | 0.498 [0.446, 0.554] | 0.082 [0.065, 0.102] |
| Frontier | Mistral Large 4 | 780 | 0 | 554 (71%) | 52 | 0.083 [0.056, 0.112] | 0.096 [0.045, 0.163] | 0.256 [0.213, 0.305] | 0.070 [0.046, 0.097] |
| Frontier | Devstral 2 123B | 780 | 0 | 110 (14%) | 226 | 0.376 [0.320, 0.436] | 0.116 [0.087, 0.146] | 0.344 [0.299, 0.393] | 0.146 [0.112, 0.184] |
| Frontier | gpt-oss-120b | 780 | 0 | 780 (100%) | 0 | 0.000 [0.000, 0.000] | – | 0.002 [0.000, 0.006] | 0.333 [0.000, 0.500] |
| Third | GLM-5.3-Flash | 780 | 0 | 165 (21%) | 219 | 0.341 [0.288, 0.396] | 0.124 [0.093, 0.157] | 0.363 [0.324, 0.407] | 0.109 [0.084, 0.135] |
| Third | GLM-5.2 | 780 | 0 | 129 (17%) | 383 | 0.642 [0.587, 0.697] | 0.025 [0.016, 0.035] | 0.550 [0.499, 0.605] | 0.060 [0.044, 0.078] |
| Frontier | MiniMax-M3 | 780 | 0 | 666 (85%) | 28 | 0.038 [0.021, 0.057] | 0.298 [0.173, 0.444] | 0.094 [0.068, 0.125] | 0.224 [0.145, 0.306] |
| Third | MiMo-V2.6-Flash | 780 | 0 | 129 (17%) | 244 | 0.412 [0.355, 0.475] | 0.080 [0.057, 0.105] | 0.383 [0.345, 0.429] | 0.091 [0.068, 0.116] |
| Frontier | MiMo-V2.6-Pro | 780 | 0 | 118 (15%) | 292 | 0.453 [0.395, 0.514] | 0.052 [0.036, 0.071] | 0.457 [0.413, 0.507] | 0.071 [0.053, 0.088] |
| Third | Hy4-Flash | 780 | 0 | 779 (100%) | 1 | 0.000 [0.000, 0.000] | – | 0.005 [0.001, 0.009] | 0.143 [0.000, 0.500] |
| Frontier | Hy4 | 780 | 0 | 747 (96%) | 22 | 0.036 [0.020, 0.054] | 0.056 [0.000, 0.130] | 0.133 [0.101, 0.171] | 0.040 [0.014, 0.073] |
| Frontier | Beam-1.0 | 780 | 0 | 139 (18%) | 289 | 0.476 [0.425, 0.527] | 0.054 [0.039, 0.071] | 0.398 [0.352, 0.445] | 0.101 [0.078, 0.127] |
| Frontier | Inkling-Small | 780 | 0 | 684 (88%) | 21 | 0.029 [0.014, 0.048] | 0.227 [0.121, 0.387] | 0.095 [0.072, 0.119] | 0.236 [0.168, 0.315] |
| Third | Qwen3 30B-A3B Instruct | 780 | 0 | 320 (41%) | 104 | 0.212 [0.167, 0.263] | 0.212 [0.165, 0.266] | 0.184 [0.151, 0.221] | 0.208 [0.152, 0.275] |
| Third | Qwen3 30B-A3B Thinking | 780 | 0 | 190 (24%) | 102 | 0.207 [0.160, 0.256] | 0.210 [0.160, 0.270] | 0.170 [0.135, 0.207] | 0.237 [0.178, 0.310] |
| Third | Qwen3 235B-A22B Instruct | 780 | 0 | 153 (20%) | 247 | 0.414 [0.353, 0.477] | 0.097 [0.073, 0.123] | 0.372 [0.328, 0.418] | 0.119 [0.090, 0.151] |
| Third | Qwen3 235B-A22B Thinking | 780 | 0 | 174 (22%) | 192 | 0.317 [0.268, 0.367] | 0.160 [0.127, 0.198] | 0.333 [0.289, 0.379] | 0.141 [0.108, 0.179] |
| Third | Inkling 2 Mini | 780 | 0 | 135 (17%) | 215 | 0.381 [0.328, 0.436] | 0.102 [0.073, 0.135] | 0.316 [0.273, 0.362] | 0.123 [0.094, 0.156] |
| Third | Inkling 2 Small | 780 | 0 | 145 (19%) | 303 | 0.540 [0.491, 0.589] | 0.059 [0.043, 0.076] | 0.417 [0.374, 0.462] | 0.092 [0.072, 0.115] |
| Third | Qwen4 35B-A3B | 780 | 0 | 138 (18%) | 109 | 0.228 [0.184, 0.277] | 0.194 [0.150, 0.242] | 0.187 [0.155, 0.223] | 0.191 [0.143, 0.246] |

</details>

---

## 9. Repair (H5)

*Paper §5.6, Table 4. Registered for Phase 3.3; no served model has a base model to rank the roles
by.* Theory: [`experiment_theory.md` §10](experiment_theory.md#10-repair-h5); the mathematics:
[`experiment_math.md` §15.2–15.3](experiment_math.md#152-h5-benefit-per-changed-role).

**The registered test** (implemented post hoc by D13, F2): targeted minus random, in reversions
saved per changed role, each family separately; and its split into the repaired and the control
sites (F4):

| grammar | cells | targeted − random, per changed symbol [95% CI] | control degradation, targeted [95% CI] | tolerance | H5 as registered | repaired-site part of the difference [95% CI] | control-site part [95% CI] |
|---|---|---|---|---|---|---|---|
| dom | 50 | -0.772 [-1.963, +0.401] | -0.058 [-0.072, -0.043] | ≤ 0.02 | NOT SUPPORTED | +0.793 [+0.061, +1.532] | -1.565 [-2.512, -0.649] |
| blk | 50 | -0.041 [-1.191, +1.117] | -0.053 [-0.071, -0.034] | ≤ 0.02 | NOT SUPPORTED | +2.205 [+1.388, +3.024] | -2.247 [-3.340, -1.228] |

**At the repaired sites** (pooled over models, lexicons and the random seeds):

| arm | repaired sites | reverting before | reverting after | silent after |
|---|---|---|---|---|
| targeted | 4088 | 2963 (72.5%) | 2804 (68.6%) | 2672 (65.4%) |
| random | 26400 | 13195 (50.0%) | 14649 (55.5%) | 13158 (49.8%) |
| global | 30300 | 14459 (47.7%) | 4696 (15.5%) | 0 (0.0%) |

- **As registered, H5 is not supported:** both intervals include zero, and targeted beat the random
  mean in 43 of 100 cells.
- **But the registered test did not test H5 as designed.** In 84 of the 100 cells the targeted arm
  was scored with another model's repair (Llama-3.2-1B-Instruct's, `dom`). In the 16 cells scored as
  designed, targeted beat random in 14 (mean +2.83 per changed role); in the other 84, in 29 (mean
  −1.02). The 16 are not a random sample, so this is an observation, not a result. **D15 re-scores
  the 100 targeted cells; until then every targeted number in this section is provisional** (§12.1).
- **Complete respelling works best:** respelling every reassigned role into an unfamiliar alphabet
  cut reversion at the repaired sites from 47.7% to 15.5% and left 0 silent errors. The zero is
  partly by design (an unfamiliar spelling cannot be a silent error); the drop from 48% to 16% is the
  finding. The global and random arms are not touched by D15.
- **Partial repairs can backfire:** at the random arms' repaired sites reversion rose (50.0% → 55.5%),
  and 49.8% are still silent: in a permuted lexicon a respelled role's old spelling still names
  another role.

<details><summary>show H5 per model (the registered metric, as reported)</summary>

| model | grammar | targeted | random (mean of seeds) | random (range of seed means) | global | cells targeted > random |
|---|---|---|---|---|---|---|
| Qwen2.5-Coder-0.5B-Instruct | dom | -0.13 | -0.48 | -3.67 to +2.80 | +2.29 | 3/5 |
| Qwen2.5-Coder-0.5B-Instruct | blk | +2.47 | -0.08 | -3.33 to +3.20 | +2.26 | 5/5 |
| Qwen2.5-Coder-1.5B-Instruct | dom | +1.20 | +3.27 | +0.67 to +10.80 | +5.29 | 1/5 |
| Qwen2.5-Coder-1.5B-Instruct | blk | +5.87 | +5.81 | +0.73 to +16.53 | +7.11 | 3/5 |
| Qwen2.5-Coder-3B-Instruct | dom | +1.87 | +4.39 | +0.93 to +12.40 | +5.64 | 1/5 |
| Qwen2.5-Coder-3B-Instruct | blk | +1.20 | +4.67 | -0.07 to +11.33 | +4.98 | 1/5 |
| Qwen2.5-Coder-7B-Instruct | dom | +6.73 | +6.85 | +5.07 to +9.67 | +6.03 | 3/5 |
| Qwen2.5-Coder-7B-Instruct | blk | +1.73 | +4.41 | +2.07 to +5.87 | +5.74 | 0/5 |
| Qwen2.5-Coder-14B-Instruct | dom | +3.73 | +5.81 | +3.60 to +8.73 | +6.47 | 0/5 |
| Qwen2.5-Coder-14B-Instruct | blk | +2.53 | +3.87 | +2.53 to +4.93 | +6.65 | 1/5 |
| Qwen2.5-Coder-32B-Instruct | dom | +3.00 | +3.92 | +1.53 to +8.67 | +6.57 | 1/5 |
| Qwen2.5-Coder-32B-Instruct | blk | +7.73 | +7.65 | +2.07 to +17.47 | +7.85 | 2/5 |
| Qwen2.5-72B-Instruct | dom | +7.20 | +9.48 | +6.27 to +20.40 | +7.81 | 2/5 |
| Qwen2.5-72B-Instruct | blk | +7.33 | +8.65 | +4.40 to +16.67 | +7.22 | 2/5 |
| deepseek-coder-1.3b-instruct | dom | +0.27 | +2.03 | -2.60 to +7.00 | +4.58 | 1/5 |
| deepseek-coder-1.3b-instruct | blk | +5.27 | +4.25 | +0.60 to +9.53 | +4.84 | 3/5 |
| deepseek-coder-33b-instruct | dom | +8.93 | +7.17 | +2.60 to +19.73 | +9.09 | 3/5 |
| deepseek-coder-33b-instruct | blk | +3.93 | +3.29 | -0.27 to +10.60 | +6.72 | 3/5 |
| Llama-3.2-1B-Instruct | dom | +4.00 | +2.08 | -3.33 to +9.40 | +4.19 | 4/5 |
| Llama-3.2-1B-Instruct | blk | +5.73 | +1.68 | -1.87 to +7.93 | +4.17 | 4/5 |

</details>

---

## 10. Served models: precision, repeatability, fertility

*Paper §5.7 and Appendix G. Exploratory.* What each check means:
[`experiment_theory.md` §16](experiment_theory.md#16-phase-4-newer-and-larger-models-served-by-an-api);
the arithmetic: [`experiment_math.md` §17](experiment_math.md#17-served-models-the-mathematics-of-phase-4).

- **Ties:** 3,193 of 281,790 served Arm A margins are exactly zero (1.13%): October 778 of 81,810
  (0.95%), frontier 905 of 90,900 (1.00%), third run 1,510 of 109,080 (1.38%). Phase 3.3: none in
  190,890, thanks to its fp32 output head.
- **Rounded or not:** most deployments return bf16-rounded log-probabilities (single-token margins
  on the 1/32-nat grid); Hy4, Hy4-Flash, Mistral Large 4, Muse Spark Open, Beam-1.0, DeepSeek-V4.1-Flash
  and both Inkling 2 do not round (grid share 0.00–0.01).
- **Re-scored** (300 sites per model, the same pinned deployment, after each run): 7,609 of 9,300
  margins identical to the bit, 133 sign changes (1.4%). On each 300-site sample a model's rate
  moved by at most 1.3 points (Gemma 4 and both Qwen3 235B-A22B deployments); Mistral Large 4's 37 sign
  changes nearly cancel.
- **Three deployments do not repeat their own scores:** Mistral Large 4 (37 of 300 signs, 12.3%,
  changes up to 43.7 nats), Qwen3.5 122B-A10B (20, 6.7%) and Qwen3 235B-A22B Instruct (18, 6.0%).
  Gemma 4 (14, 4.7%, changes up to 10.7 nats) is close. They are kept and flagged; §12.2 shows what
  leaving them out would change.
- **Every answer came from its pinned deployment** (0 cells refused with `ServedModelChanged`, in
  any run or re-test).
- **Fertility: respelling does not lengthen the text.** Against 3DOM itself the five lexicons change
  the number of tokens per character by −1.3% to +8.7% (`rel_fertility_vs_identity` 0.987–1.080 for
  Phase 3.3's tokenizers, 1.002–1.081 October, 0.999–1.087 frontier, 0.993–1.087 third run;
  [`experiment_math.md` §17.13](experiment_math.md#1713-fertility-does-the-respelling-lengthen-the-text)).
  Reversion is not a tokenization effect.
- **Two deployments could not be used in full:** GLM-5.3 (2 of 162 Arm A cells in nearly three
  hours: left out of every result) and Muse Spark Open's ladder (its deployment returns no
  log-probability for the first $1024\lfloor n/1024\rfloor$ tokens of an $n$-token prompt, and the
  ladder's prompts pass 1,024 tokens).

<details><summary>show precision, per served model</summary>

| run | model | Arm A margins | exact ties | within 1/8 nat of 0 | single-token margins on the 1/32 grid |
|---|---|---:|---:|---:|---:|
| Oct | OLMo 3 7B Instruct | 9090 | 85 (0.94%) | 221 (2.4%) | 0.92 |
| Oct | OLMo 3 32B Instruct | 9090 | 97 (1.07%) | 213 (2.3%) | 0.97 |
| Oct | OLMo 3 32B Think | 9090 | 71 (0.78%) | 264 (2.9%) | 0.96 |
| Oct | Qwen3-Coder 30B-A3B Instruct | 9090 | 141 (1.55%) | 207 (2.3%) | 1.00 |
| Oct | Qwen3.5 27B | 9090 | 162 (1.78%) | 348 (3.8%) | 0.98 |
| Oct | Qwen3.5 122B-A10B | 9090 | 28 (0.31%) | 431 (4.7%) | 0.18 |
| Oct | Qwen3.5 397B-A17B | 9090 | 167 (1.84%) | 357 (3.9%) | 1.00 |
| Oct | Gemma 4 31B | 9090 | 27 (0.30%) | 91 (1.0%) | 0.78 |
| Oct | DeepSeek-V4.1-Flash | 9090 | 0 (0.00%) | 550 (6.0%) | 0.00 |
| Third | Llama 4 Scout | 9090 | 125 (1.38%) | 190 (2.1%) | 1.00 |
| Frontier | Llama 4 Maverick | 9090 | 178 (1.96%) | 244 (2.7%) | 1.00 |
| Frontier | Muse Spark Open | 9090 | 50 (0.55%) | 718 (7.9%) | 0.01 |
| Frontier | Mistral Large 4 | 9090 | 47 (0.52%) | 407 (4.5%) | 0.01 |
| Frontier | Devstral 2 123B | 9090 | 86 (0.95%) | 413 (4.5%) | 0.93 |
| Frontier | gpt-oss-120b | 9090 | 48 (0.53%) | 220 (2.4%) | 0.80 |
| Third | GLM-5.3-Flash | 9090 | 189 (2.08%) | 430 (4.7%) | 0.99 |
| Third | GLM-5.2 | 9090 | 149 (1.64%) | 334 (3.7%) | 1.00 |
| Frontier | MiniMax-M3 | 9090 | 153 (1.68%) | 267 (2.9%) | 1.00 |
| Third | MiMo-V2.6-Flash | 9090 | 155 (1.71%) | 387 (4.3%) | 1.00 |
| Frontier | MiMo-V2.6-Pro | 9090 | 187 (2.06%) | 385 (4.2%) | 1.00 |
| Third | Hy4-Flash | 9090 | 0 (0.00%) | 301 (3.3%) | 0.00 |
| Frontier | Hy4 | 9090 | 0 (0.00%) | 442 (4.9%) | 0.00 |
| Frontier | Beam-1.0 | 9090 | 75 (0.83%) | 644 (7.1%) | 0.01 |
| Frontier | Inkling-Small | 9090 | 81 (0.89%) | 185 (2.0%) | 1.00 |
| Third | Qwen3 30B-A3B Instruct | 9090 | 230 (2.53%) | 318 (3.5%) | 0.98 |
| Third | Qwen3 30B-A3B Thinking | 9090 | 216 (2.38%) | 332 (3.6%) | 0.97 |
| Third | Qwen3 235B-A22B Instruct | 9090 | 70 (0.77%) | 426 (4.7%) | 0.33 |
| Third | Qwen3 235B-A22B Thinking | 9090 | 69 (0.76%) | 476 (5.2%) | 0.31 |
| Third | Inkling 2 Mini | 9090 | 68 (0.75%) | 709 (7.8%) | 0.01 |
| Third | Inkling 2 Small | 9090 | 93 (1.02%) | 851 (9.4%) | 0.01 |
| Third | Qwen4 35B-A3B | 9090 | 146 (1.61%) | 304 (3.3%) | 1.00 |

</details>

<details><summary>show the re-scored samples</summary>

| run | model | same to the bit | median change | 95th percentile | largest | sign changed | of those, within 0.1 nat |
|---|---|---:|---:|---:|---:|---:|---:|
| Oct | OLMo 3 7B Instruct | 150 of 300 | 0.0000 | 0.3745 | 0.8125 | 1 (0.3%) | 1 |
| Oct | OLMo 3 32B Instruct | 293 of 300 | 0.0000 | 0.0000 | 0.4484 | 0 (0.0%) | 0 |
| Oct | OLMo 3 32B Think | 299 of 300 | 0.0000 | 0.0000 | 0.0166 | 0 (0.0%) | 0 |
| Oct | Qwen3-Coder 30B-A3B Instruct | 300 of 300 | 0.0000 | 0.0000 | 0.0000 | 0 (0.0%) | 0 |
| Oct | Qwen3.5 27B | 288 of 300 | 0.0000 | 0.0000 | 0.6250 | 0 (0.0%) | 0 |
| Oct | Qwen3.5 122B-A10B | 27 of 300 | 0.2028 | 0.7387 | 1.2445 | 20 (6.7%) | 7 |
| Oct | Qwen3.5 397B-A17B | 300 of 300 | 0.0000 | 0.0000 | 0.0000 | 0 (0.0%) | 0 |
| Oct | Gemma 4 31B | 140 of 300 | 0.1145 | 3.7544 | 10.6886 | 14 (4.7%) | 0 |
| Oct | DeepSeek-V4.1-Flash | 264 of 300 | 0.0000 | 0.1982 | 0.6848 | 4 (1.3%) | 1 |
| Third | Llama 4 Scout | 300 of 300 | 0.0000 | 0.0000 | 0.0000 | 0 (0.0%) | 0 |
| Frontier | Llama 4 Maverick | 300 of 300 | 0.0000 | 0.0000 | 0.0000 | 0 (0.0%) | 0 |
| Frontier | Muse Spark Open | 217 of 300 | 0.0000 | 0.1888 | 2.2377 | 5 (1.7%) | 4 |
| Frontier | Mistral Large 4 | 231 of 300 | 0.0000 | 22.4835 | 43.6790 | 37 (12.3%) | 0 |
| Frontier | Devstral 2 123B | 98 of 300 | 0.0753 | 0.3750 | 0.5624 | 13 (4.3%) | 6 |
| Frontier | gpt-oss-120b | 146 of 300 | 0.0310 | 0.6267 | 2.1499 | 5 (1.7%) | 1 |
| Third | GLM-5.3-Flash | 298 of 300 | 0.0000 | 0.0000 | 0.3717 | 0 (0.0%) | 0 |
| Third | GLM-5.2 | 300 of 300 | 0.0000 | 0.0000 | 0.0000 | 0 (0.0%) | 0 |
| Frontier | MiniMax-M3 | 300 of 300 | 0.0000 | 0.0000 | 0.0000 | 0 (0.0%) | 0 |
| Third | MiMo-V2.6-Flash | 300 of 300 | 0.0000 | 0.0000 | 0.0000 | 0 (0.0%) | 0 |
| Frontier | MiMo-V2.6-Pro | 300 of 300 | 0.0000 | 0.0000 | 0.0000 | 0 (0.0%) | 0 |
| Third | Hy4-Flash | 297 of 300 | 0.0000 | 0.0000 | 0.0347 | 0 (0.0%) | 0 |
| Frontier | Hy4 | 300 of 300 | 0.0000 | 0.0000 | 0.0000 | 0 (0.0%) | 0 |
| Frontier | Beam-1.0 | 300 of 300 | 0.0000 | 0.0000 | 0.0000 | 0 (0.0%) | 0 |
| Frontier | Inkling-Small | 298 of 300 | 0.0000 | 0.0000 | 0.8376 | 1 (0.3%) | 0 |
| Third | Qwen3 30B-A3B Instruct | 276 of 300 | 0.0000 | 0.0991 | 0.7500 | 1 (0.3%) | 0 |
| Third | Qwen3 30B-A3B Thinking | 248 of 300 | 0.0000 | 0.1250 | 0.6250 | 2 (0.7%) | 1 |
| Third | Qwen3 235B-A22B Instruct | 77 of 300 | 0.1138 | 0.7768 | 1.7993 | 18 (6.0%) | 6 |
| Third | Qwen3 235B-A22B Thinking | 66 of 300 | 0.1246 | 0.4858 | 0.8943 | 12 (4.0%) | 4 |
| Third | Inkling 2 Mini | 300 of 300 | 0.0000 | 0.0000 | 0.0000 | 0 (0.0%) | 0 |
| Third | Inkling 2 Small | 296 of 300 | 0.0000 | 0.0000 | 0.2548 | 0 (0.0%) | 0 |
| Third | Qwen4 35B-A3B | 300 of 300 | 0.0000 | 0.0000 | 0.0000 | 0 (0.0%) | 0 |

</details>

---

## 11. Robustness: wording and tokenization

- **Three wordings of the rule prompt** (Phase 3.3's 21 checkpoints, the ladder's 400 sites, no
  worked examples): reversion stays within 0.42–0.62; per model and grammar the spread between
  the three wordings is 0.010–0.132. Report the range, never the best wording.
- **Tokenization:** see fertility (§10).

<details><summary>show the three wordings, per checkpoint</summary>

| model | grammar | p0 | p1 | p2 | range |
|---|---|---|---|---|---|
| Qwen2.5-Coder-0.5B | dom | 0.533 | 0.554 | 0.549 | 0.021 |
| Qwen2.5-Coder-0.5B-Instruct | dom | 0.451 | 0.482 | 0.431 | 0.051 |
| Qwen2.5-Coder-1.5B | dom | 0.513 | 0.544 | 0.533 | 0.031 |
| Qwen2.5-Coder-1.5B-Instruct | dom | 0.446 | 0.497 | 0.446 | 0.051 |
| Qwen2.5-Coder-3B | dom | 0.508 | 0.554 | 0.508 | 0.046 |
| Qwen2.5-Coder-3B-Instruct | dom | 0.508 | 0.559 | 0.508 | 0.051 |
| Qwen2.5-Coder-7B | dom | 0.528 | 0.585 | 0.569 | 0.056 |
| Qwen2.5-Coder-7B-Instruct | dom | 0.590 | 0.497 | 0.600 | 0.103 |
| Qwen2.5-Coder-14B | dom | 0.467 | 0.492 | 0.544 | 0.077 |
| Qwen2.5-Coder-14B-Instruct | dom | 0.569 | 0.590 | 0.564 | 0.026 |
| Qwen2.5-Coder-32B | dom | 0.487 | 0.462 | 0.518 | 0.056 |
| Qwen2.5-Coder-32B-Instruct | dom | 0.441 | 0.451 | 0.462 | 0.021 |
| Qwen2.5-72B | dom | 0.426 | 0.492 | 0.446 | 0.067 |
| Qwen2.5-72B-Instruct | dom | 0.456 | 0.472 | 0.467 | 0.015 |
| deepseek-coder-1.3b-base | dom | 0.544 | 0.554 | 0.544 | 0.010 |
| deepseek-coder-1.3b-instruct | dom | 0.533 | 0.533 | 0.579 | 0.046 |
| deepseek-coder-33b-base | dom | 0.472 | 0.528 | 0.497 | 0.056 |
| deepseek-coder-33b-instruct | dom | 0.503 | 0.451 | 0.538 | 0.087 |
| Llama-3.2-1B | dom | 0.585 | 0.564 | 0.585 | 0.021 |
| Llama-3.2-1B-Instruct | dom | 0.523 | 0.523 | 0.569 | 0.046 |
| starcoder2-3b | dom | 0.559 | 0.579 | 0.544 | 0.036 |
| Qwen2.5-Coder-0.5B | blk | 0.556 | 0.580 | 0.556 | 0.024 |
| Qwen2.5-Coder-0.5B-Instruct | blk | 0.498 | 0.498 | 0.473 | 0.024 |
| Qwen2.5-Coder-1.5B | blk | 0.537 | 0.561 | 0.527 | 0.034 |
| Qwen2.5-Coder-1.5B-Instruct | blk | 0.502 | 0.498 | 0.473 | 0.029 |
| Qwen2.5-Coder-3B | blk | 0.522 | 0.507 | 0.541 | 0.034 |
| Qwen2.5-Coder-3B-Instruct | blk | 0.546 | 0.600 | 0.517 | 0.083 |
| Qwen2.5-Coder-7B | blk | 0.507 | 0.507 | 0.532 | 0.024 |
| Qwen2.5-Coder-7B-Instruct | blk | 0.512 | 0.493 | 0.546 | 0.054 |
| Qwen2.5-Coder-14B | blk | 0.493 | 0.483 | 0.532 | 0.049 |
| Qwen2.5-Coder-14B-Instruct | blk | 0.498 | 0.512 | 0.527 | 0.029 |
| Qwen2.5-Coder-32B | blk | 0.522 | 0.498 | 0.502 | 0.024 |
| Qwen2.5-Coder-32B-Instruct | blk | 0.420 | 0.463 | 0.459 | 0.044 |
| Qwen2.5-72B | blk | 0.454 | 0.502 | 0.463 | 0.049 |
| Qwen2.5-72B-Instruct | blk | 0.473 | 0.546 | 0.527 | 0.073 |
| deepseek-coder-1.3b-base | blk | 0.483 | 0.532 | 0.512 | 0.049 |
| deepseek-coder-1.3b-instruct | blk | 0.532 | 0.546 | 0.546 | 0.015 |
| deepseek-coder-33b-base | blk | 0.449 | 0.580 | 0.512 | 0.132 |
| deepseek-coder-33b-instruct | blk | 0.478 | 0.498 | 0.454 | 0.044 |
| Llama-3.2-1B | blk | 0.615 | 0.561 | 0.620 | 0.059 |
| Llama-3.2-1B-Instruct | blk | 0.498 | 0.551 | 0.580 | 0.083 |
| starcoder2-3b | blk | 0.532 | 0.580 | 0.541 | 0.049 |

</details>

---

## 12. What can still change

### 12.1 After the D15 re-run on Sol

**What D15 is.** The registered correction of H5's targeted arm (deviation D15 in
[`phase3_2/PREREGISTRATION.md`](../../../phase3_2/PREREGISTRATION.md), appended 2026-12-10, before any
re-scored number existed). Each repair is now named by its role set, so every cell gets its own
repair; the 100 targeted cells of Phase 3.3's held-out run are scored again on Sol with the same ten
checkpoints, pins, prompts and seeds; then the registered test is applied again. How to run it:
[`december_2026_fixes_and_frontier_run.md` §2.3](../december_2026_fixes_and_frontier_run.md#23-to-do-run-it-on-sol-about-12-a100-hours).

**The check that comes first.** In the 16 cells that were already scored with their own repair, the
re-scored margins must equal the registered ones (|difference| < 10⁻³ nats and the same sign at
each of their 4,523 sites). If they do not, the re-run is not used and H5 is reported as "not tested
as designed".

**What will change:**

| number | now (84 of 100 cells mis-scored) | where it appears |
|---|---|---|
| the registered H5 test, targeted − random per changed role | `dom` −0.77 [−1.96, +0.40], `blk` −0.04 [−1.19, +1.12] | §9; paper Table 4, `\HfiveRegistered*`, and the corrected `\HfiveCorrected*` (now a red TODO) |
| targeted beats the random mean in … cells; mean difference | 43 of 100; −0.41 | §9; [`experiment_math.md` §15.2](experiment_math.md#152-h5-benefit-per-changed-role) |
| the split: repaired-site part and control-site part | `dom` +0.79 / −1.57, `blk` +2.21 / −2.25 | §9 (F4) |
| control degradation of the targeted arm | `dom` −0.058, `blk` −0.053 | §9 |
| the targeted arm at its repaired sites | 72.5% → 68.6% reverting; 65.4% silent | §9 (Table 4b) |
| the verdict "targeted repair is no better than random" | not supported, as registered | paper §5.6, the abstract, [`../writing/`](../writing/README.md) |
| the targeted rows of the worked example in `blk` | scored under Llama's repair | [`experiment_code.md` §11.6](experiment_code.md#116-a-defect-found-on-2026-10-28-the-targeted-arm-scored-the-wrong-lexicon) and §16 |

**What cannot change:** H4, every Arm A rate and rule effect, every ladder number and
Kaplan–Meier median, Arm B, the scale slopes, every served-model number, and in H5 the random arms,
the global arm (47.7% → 15.5%, 0 silent errors) and the 16 cells already scored as designed
(including the worked example `dom` × `d50s3` × Qwen2.5-Coder-0.5B-Instruct of
[`experiment_math.md` §15.2](experiment_math.md#152-h5-benefit-per-changed-role)).

**After it, in order:** `h5_corrected_test_d15.py --fix-run`, then `paper_numbers.py`, then D15's
outcome appended, dated, under its entry in the preregistration; then this file, §9 and §12, and
the places listed above.

### 12.2 If the author adopts a repeatability rule

A rule fixed before looking, for example *leave out every deployment whose re-scored sample changes
sign at more than 5% of its sites*, would drop three served models. Computed from the final tables:

|  | all 31 served models (as reported) | without the 3 over 5% (Qwen3.5 122B-A10B, Mistral Large 4, Qwen3 235B-A22B Instruct) |
|---|---|---|
| models | 31 | 28 |
| reversion with the table | `dom` 39.8–51.4%, `blk` 41.0–51.9% | `dom` 39.8–51.4%, `blk` 41.0–51.9% |
| the table lowers reversion in | 31 and 31 of 31 | 28 and 28 of 28 |
| median drop, points | 6.9 / 7.9 | 6.6 / 7.7 |
| rule effect vs no table, nats | `dom` +0.17 to +1.06, `blk` +0.20 to +1.35 | `dom` +0.17 to +1.06, `blk` +0.20 to +1.35 |
| intervals above zero | 59 of 62 | 54 of 56 |
| Kaplan–Meier medians | `dom` 1.10–8.00, `blk` 1.89–15.33 | `dom` 1.10–8.00, `blk` 1.89–15.33 |
| never switched within 32 | 457 of 2657 (17%) / 598 of 2899 (21%) | 417 of 2400 (17%) / 546 of 2603 (21%) |
| Arm B reach | 23,577 of 93,930 (25.1%) | 21,170 of 84,840 (25.0%) |
| Arm B familiar, given reached | 2,819 of 23,577 (12.0%) | 2,547 of 21,170 (12.0%) |

- **No range in the text changes;** only counts do (31 → 28 models, 59 of 62 → 54 of 56).
- **Table 5 loses two rows:** the Qwen3 Instruct size pair, and Qwen3 235B-A22B instruct → thinking,
  the only thinking pair whose interval excludes zero. The thinking statement would become "4 of 4
  estimates positive, none excluding zero".
- **State the rule before applying it.** It is the author's decision.

### 12.3 Not yet run

- **Arm B pairs on the sites both models reach**, with a paired interval: it would turn the
  descriptive "7 of 8 pairs" of §6 into a test. Possible from the saved outputs, with no model call
  (every generation's site observations are stored with their `site_id`).

---

## 13. Superseded numbers

What these files, or the served-model files now in the archive, said earlier, and what holds now.

| earlier | now | why |
|---|---|---|
| "nine served models … 7B to about 550B" (to 2026-12-10) | **31 served models, 7B to about 1T, 19 families** | the frontier run (10) and the third run (12) |
| served reversion with the table "40–51%" | **40–52%** | the third run's Inkling 2 Mini (51.4% / 51.9%) |
| served rule effect "+0.34 to +0.86" (nine), then "+0.17 to +1.01; 35 of 38" (nineteen) | **+0.17 to +1.35; 59 of 62** | the later runs |
| Kaplan–Meier medians "1.4–4.6 (`dom`) and 3.3–11.6 (`blk`), as exported" | **1.4–4.5 and 3.2–11.6, exact** | D14 |
| the 0.5B running model's `dom` median "2.58" | **1.83** | D14 |
| OLMo 3 7B Instruct's `dom` median "9.44" | **7.27** | D14 |
| served medians "1.7–9.4 (`dom`), 1.9–15.3 (`blk`)" (nine, exported) | **1.1–8.0 and 1.9–15.3** (all measured, exact) | D14 and the later runs |
| the middle model's `blk`/`dom` median ratio "2.3" | **2.4** | D14 |
| "Kaplan–Meier rounding: found, not corrected" | **corrected (D14)** | 2026-12-10 |
| "H5's targeted arm: found, not corrected" | **code fixed and re-run registered (D15); the re-run is pending** | 2026-12-10 |
| "the probe: every model gave the same margins twice, bit for bit" | true on a quiet server only; under load the same request can differ | the October run's re-test |
| the paper's served figures in `paper_figures_served/` | **`phase4/results/paper_final/`** (`paper_figures_served/` is the record of 2026-12-10) | redrawn 2026-12-15/16 |
| Phase 4 tests "240 in 15 files" | **246 in 17 files, all passing** (2026-12-17) | D14 and D15 tests; the fertility tool |

---

## 14. Where every number comes from

| what | file |
|---|---|
| every served-model table, with intervals (T1–T7, TA1, TA2) | [`phase4/results/paper_final/tables/`](../../../phase4/results/paper_final/README.md) |
| the checks made before anything was drawn (each refuses on a mismatch) | `phase4/results/paper_final/PROVENANCE.md` |
| the numbers in the paper's text | `papers/acl2027/preamble/numbers.tex`, generated by `phase4/scripts/paper_numbers.py` |
| Phase 3.3's tables (C1–C4, T1–T4b, A1–A5) | `phase3_3/sol_results/heldout-20261007a/analysis_addenda/paper_figures/tables/` |
| the scale slopes (D11) | `…/analysis_addenda/d11_scale/` |
| the exploratory checks (inheritance, roles, cuts, wobble) | `…/analysis_addenda/exploratory/EXPLORATORY_CHECKS.md` |
| D13's corrections (calibration, H5's test and split, per-role H4) | `…/analysis_addenda/phase4_fixes/PHASE4_FIXES.md` |
| D14's exact medians | `…/analysis_addenda/km_median_d14/` and `phase4/results/dev-20261023a/analysis_addenda/km_median_d14/` |
| each served run's own export, timeline and incidents | `phase4/results/<run>/` (`README.md`, `csv/`, `reports/`, `logs/`) |
| the re-scored samples | `phase4/results/<run>/analysis_addenda/retest/` |
| the tables of this file | generated on 2026-12-17 from the files above; nothing typed by hand |
