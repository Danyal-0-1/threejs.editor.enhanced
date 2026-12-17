# The research in depth

*Written 2026-10-28; updated 2026-12-17. Start here.*

> **What changed on 2026-12-17.** The results are final (2026-12-16), and these files now hold them:
> Phase 3.3's preregistered run and all **31 served models** of Phase 4's three runs. The
> served-model explanations (`api_models_results_explained/`, 00–09) were merged in, and the
> originals moved to [`archive/`](../../../archive/phase4_api_models_results_explained/00_complete_results.md);
> the material for writing the paper (the final results for writing, the claim strengths, the paper
> plans, the literature review) moved to [`../writing/`](../writing/README.md). This folder moved too:
> it was `explanations/research_in_depth/`. [Where each merged piece went](#where-the-served-model-explanations-went),
> and [what can still change a number](#what-can-still-change).

These files explain the whole research in one place, at the depth of
[`experiment_math.md`](experiment_math.md): what the research asks, why every part of it is
built the way it is, the mathematics behind every number, and every step of the code, in both
of the experiment's languages (`dom` and `blk`). Read them to get the fundamental picture first;
the earlier explanation sets then become reference material.

---

## The six files

| file | what it teaches | read it |
|---|---|---|
| **README.md** (this file) | the research on one page, the pipeline in one picture, the running example | first |
| [`experiment_theory.md`](experiment_theory.md) | the question; the language 3DOM and its two grammars; lexicons; decision sites; the four measurements (Arm A, the ladder, Arm B, H5) and the hypotheses; the design that makes a result confirmatory; what was found; the 31 served models | second |
| [`experiment_results.md`](experiment_results.md) (added 2026-12-17) | every result, final, model by model, with its interval: all 41 post-trained models and Phase 3.3's base models; what can still change, and the numbers it superseded | whenever you need a number |
| [`experiment_math.md`](experiment_math.md) | every equation, derived and worked with real numbers. Improved from Phase 3.3's [`experiment_math.md`](../../phase3_3/sol_experiment_explained/experiment_math.md), which stays unchanged where it is | third, slowly |
| [`experiment_code.md`](experiment_code.md) | what the code computes, step by step, in both languages: the language library, sites, prompts, the scorer, Arm A, the ladder, Arm B, H4, H5 and H2 | fourth |
| [`experiment_pipeline.md`](experiment_pipeline.md) | how the code runs: configurations, the split and the freeze, crash-safe storage, Slurm jobs on Sol, the API path for served models, merging, exporting, reports, the analyses after a run, and the tests | fifth |

Each file is self-contained and can be read alone. Each ends with practice questions.

---

## The research on one page

**The question.** Code models carry strong habits about what familiar symbols mean: `.` is a CSS
class, `#` an id, `mesh` a 3D mesh. A domain-specific language (DSL) is often specified to the
model in its prompt. When that specification reassigns a familiar spelling, does the model follow
the specification, or does the old habit win? When the habit wins, the program still runs but
does the wrong thing. We call that a **reversion**.

**The instrument.**

- **3DOM**, a small language for editing Three.js 3D scenes with CSS-like selectors and
  jQuery-like operation chains, formalised in Phase 1.
- **Lexicons** (φ-maps) that **respell** 3DOM by permuting familiar spellings among roles of the
  same shape: under the lexicon `d50s3`, the keyword for meshes is written `camera`, and `mesh`
  now means groups.
- **Two grammar families** for the same programs: `dom` (the jQuery-like syntax) and `blk` (a
  block syntax built for this study).
- **Decision sites**: the exact places in a program where a respelled terminal must be written,
  kept only when the familiar spelling there would still parse but mean something else
  (a **semantic collision**).

**The four measurements.**

| measurement | question | how |
|---|---|---|
| **Arm A** | which spelling does the model prefer at the site? | the margin M = log P(correct) − log P(familiar), with the token table in the prompt (`rule`), without it (`norule`), and with a length-matched control |
| **the ladder** (primary endpoint `k*`) | how many worked examples until it switches? | M again with 0, 1, 2, 4, 8, 16, 32 leak-free example programs; `k*` = first crossing above zero; Kaplan–Meier over sites |
| **Arm B** | what does it actually write? | free generation from a natural-language request; reach the site, then reversion given reach |
| **H5** | can the risky spellings be repaired? | respell only the predicted-risky roles; compare with random and global respelling |

**The hypotheses** (preregistered 2026-10-02): **H4**, a base checkpoint's own margin at a site
predicts which sites its instruction-tuned twin gets wrong (confirmatory, primary claim); the
**`k*` endpoint**; **H5**, targeted repair beats random repair per changed symbol (confirmatory);
**H2**, a prior × local-context interaction (exploratory; not testable).

**The design.** Everything was built and calibrated on development cells, **frozen**, then tested
once on held-out mappings with 21 models from 0.5B to 72B (Phase 3.3, on ASU's Sol cluster). Phase 4
then scored 31 newer and larger models served by the ASU RC LLM API, 7B to about 1T, on the same cells,
in three runs (exploratory).

**What was found** (final, 2026-12-16; Phase 3.3 held-out unless marked; every number with its
interval in [`experiment_results.md`](experiment_results.md)):

- With the token table in the prompt, every model still reverts at **40–56%** of sites (the ten
  instruct models 40–53%; the 31 served models **40–52%**). Size does not change it, up to about 1T.
- The table helps: averaged over the five lexicons, it moves the margin toward the correct spelling
  by +0.16 to +0.62 nats (served: +0.17 to +1.35), and no interval lies below zero. That is not
  enough to flip most sites: reversion falls by about 5 points on average (12 at most; for
  Qwen2.5-Coder-7B-Instruct in `dom` it rises by 1.5). For the served models it falls in all 31, by a
  median of 7–8 points. A filler of the same length does nothing.
- **H4 is supported** in all 20 tests (10 pairs × 2 grammars): AUROC 0.76–0.96, well above every
  baseline. *Exploratory:* the own base beats a consensus of unrelated base models in all 20 groups,
  so about half the signal is shared difficulty and the rest is inherited.
- Models first switch after a median of **1.4–4.5** examples in `dom` and **3.2–11.6** in `blk`
  (exact, D14; served 1.1–8.0 and 1.9–15.3). 18% of initially wrong sites never switch within 32.
  Among the sites that switch, the first switch takes about 2 examples, a lasting one about 8, and
  31% fall back.
- **H5 was not supported** as reported, but its targeted arm was not scored as designed; the
  corrected re-run (D15) is registered and waits for Sol. Respelling *every* reassigned role cut
  reversion at the repaired sites from 48% to 16%, with no silent errors.
- In free generation, Phase 3.3's models reach a site 13.5% of the time and then write the familiar
  spelling 19.8% of the time (served: 25.1% and 12.0%); verbs revert most. Eight served models mostly
  write reasoning, notes or nothing instead of a program, so generation is read model by model.
- *Exploratory, served:* within one lab, only one of eleven size pairs changes (Inkling 2, about −8
  points, also with a change of precision); thinking versions revert slightly more than instruct
  versions of the same weights.

---

## The pipeline in one picture

```
 1 MATERIALS               2 SITES                       3 PROMPTS                 4 SCORING (one model at a time)
 ───────────               ───────                       ─────────                 ───────────────────────────────
 3DOM grammar              render each of the 80         rule: the token table     Arm A: M at every site,
 43 terminals       ──►    templates in dom and blk ──►  norule: roles only   ──►    three conditions
 80 templates (IR)         under each lexicon; keep      length-matched control    ladder: M with 0…32 examples
 lexicons φ (JSON)         SEMANTIC sites; one site      + worked examples         Arm B: one program per request
                           per prefix in each cell       + NL requests             H5: M under repaired lexicons
                           → 1,515 sites per grammar

 5 STORAGE                     6 ANALYSIS                                        7 REPORTING
 ─────────                     ──────────                                        ───────────
 one atomic shard per   ──►    reversion and rule effect (template bootstrap) ──► 19 CSVs, 24 plot files,
 cell + done-marker;           k*, Kaplan–Meier medians                           10 reports; paper figures
 merge, validate               H4: AUROC vs baselines, C1/C2 with Holm            and tables (scripts after
                               H5: reversions saved per changed role              the run)
                               Arm B: reach, reversion given reach

 GOVERNANCE around all of it: registered split → development run → DEV_FREEZE.json → unlock → held-out run
```

---

## The running example

Every file follows one abstract program, template **`t011`**, through the whole research:
*"Set the metalness of meshes directly inside objects of class 'frame' directly inside the object
with id 'panel' to 0.8."*

| | `dom` | `blk` |
|---|---|---|
| 3DOM (identity) | `(function(){ $S('#panel>.frame>mesh').metalness(0.8); })();` | `$S '#panel>.frame>mesh' { metalness 0.8; }` |
| lexicon `d50s3` | `(function(){ $S('.panel>#frame>camera')#metalness(0.8); })();` | `$S '.panel>#frame>camera' { metalness 0.8; }` |

The site followed most closely is the type keyword: **correct `camera`, familiar `mesh`**. Under
`d50s3`, `mesh` means *group* objects, so writing it still parses but selects groups instead of
meshes.

What happened at this site in the held-out run, for the Qwen2.5-Coder-0.5B pair:

| | `dom` | `blk` |
|---|---:|---:|
| base model, margin with the table | −4.512 | −3.755 |
| instruct model, margin with the table | −0.638 (reverts) | −0.215 (reverts) |
| H4: base risk → frozen calibrated probability that the instruct model reverts | 4.512 → 0.977 | 3.755 → 0.956 |
| ladder: examples until the base model switches (`k*`) | 1.57 | 11.95 |

In free generation (Arm B), Qwen2.5-Coder-1.5B-Instruct wrote `$S '.panel>#frame>mesh' { metalness 0.8; }`
in `blk`: the class sigil right, the keyword reverted. DeepSeek-Coder-33B-Instruct wrote the target
exactly. In `dom`, no model reproduced the program up to this site.

The development example of Phase 3.3's guides, site `dom:d50s1:t011:T_TYPE_MESH:0` (correct
`light`, familiar `mesh`), is the same template under another lexicon, and
[`experiment_math.md`](experiment_math.md) keeps it beside the held-out one.

---

## How these files relate to the earlier explanations

| earlier set | what it is | after reading these files |
|---|---|---|
| [`phase3_3/sol_experiment_explained/`](../../phase3_3/sol_experiment_explained/00_complete_guide.md) | the Sol design, concept by concept (10 points each); `EXPERIMENT_IN_ONE_FILE.md`; the original `experiment_math.md` | reference for any one concept's tests and failure modes |
| [`phase3_3/heldout_results_explained/`](../../phase3_3/heldout_results_explained/00_complete_results.md) | every held-out result, in tables | the source of the result tables |
| [`phase4/fixes_before_phase4/`](../fixes_before_phase4/README.md) | the post-hoc corrections of 2026-10-21 (deviation D13) | what changed after the results |
| [`archive/phase4_api_models_results_explained/`](../../../archive/phase4_api_models_results_explained/00_complete_results.md) | the served-model explanations of October–December (00–09), **merged into these files on 2026-12-17** | the dated record of each run, as written at the time |
| [`phase4/writing/`](../writing/README.md) | the final results for writing the paper, the claim strengths, the paper plans, the literature review | what to write, and how strongly |
| [`phase4/december_2026_fixes_and_frontier_run.md`](../december_2026_fixes_and_frontier_run.md) | D14, D15 and the frontier run, as of 2026-12-10, with the commands for D15's re-run on Sol | the runbook for the last pending run |
| [`phase1`](../../phase1/phase1.md), [`phase2`](../../phase2/phase2.md), [`phase3`](../../phase3/phase3_explained/00_complete_phase3_guide.md), [`phase3_2`](../../phase3_2/phase3_2_explained/00_complete_phase3_2_guide.md) | how each layer was built | the history of each design choice |

These files do not change any number. Where they state a result, the source is the run's own
files; where they compute something new, the computation is shown.

### Where the served-model explanations went

| archived file | its content is now in |
|---|---|
| `00` the October run's results, `09` the frontier run's, and the final results of all 31 | [`experiment_results.md`](experiment_results.md) (every table, model by model) and [`experiment_theory.md` §15–16](experiment_theory.md#16-phase-4-newer-and-larger-models-served-by-an-api); the writing version: [`../writing/phase4_10_final_results_for_writing.md`](../writing/phase4_10_final_results_for_writing.md) |
| `01` theory: pins, rounding, batching, quantization, mixtures of experts, instruct and thinking, empty outputs | [`experiment_theory.md` §16.2–16.11](experiment_theory.md#162-development-evidence-why-every-served-number-is-exploratory) |
| `02` mathematics, worked by hand | [`experiment_math.md` §17](experiment_math.md#17-served-models-the-mathematics-of-phase-4) (§17.7–17.13 added) |
| `03` code and pipeline: the probe, the pins, the stall and its fix, one site through the API | [`experiment_code.md` §6.4](experiment_code.md#64-served-models-apiapiscorer) and [`experiment_pipeline.md` §9](experiment_pipeline.md#9-running-served-models-the-api-path) |
| `04` the retyping plan | [`experiment_code.md` §18](experiment_code.md#18-retyping-the-served-model-path), with today's line numbers |
| `05` the mental image | [`experiment_theory.md` §18.5](experiment_theory.md#185-the-served-models-as-a-picture) |
| `06` what the served models add to the paper | [`../writing/phase4_06_publishability_and_paper.md`](../writing/phase4_06_publishability_and_paper.md) (moved, not merged) |
| `07` the knowledge check | new practice questions in all four files |
| `08` issues and superseded numbers | [`experiment_code.md` §17](experiment_code.md#17-the-defect-history-what-each-guard-in-the-code-is-for) (the guards), [`experiment_pipeline.md` §9.3–9.4](experiment_pipeline.md#93-the-network-and-retries) (the incidents), [`experiment_results.md` §13](experiment_results.md#13-superseded-numbers) (the superseded numbers) |
| `10` the final results for writing | moved to [`../writing/`](../writing/phase4_10_final_results_for_writing.md); its numbers are in [`experiment_results.md`](experiment_results.md) |
| D14 and D15 (December) | [`experiment_math.md` §10.10, §15.5](experiment_math.md#1010-a-floating-point-trap-in-the-median), [`experiment_code.md` §11.7, §13.2](experiment_code.md#117-the-fix-of-d15-as-implemented), [`experiment_theory.md` §10.5](experiment_theory.md#105-d15-the-correction-and-what-it-will-change) |

---

## Two faults in the frozen analysis code

| fault | status on 2026-12-17 |
|---|---|
| 1. H5's targeted arm scored with another model's repair | **code fixed and re-run registered (D15, 2026-12-10); the re-run on Sol is pending.** Until it runs, the targeted numbers are provisional ([`experiment_code.md` §11.7](experiment_code.md#117-the-fix-of-d15-as-implemented), [`experiment_math.md` §15.5](experiment_math.md#155-h5-after-d15-what-the-re-run-can-and-cannot-change)) |
| 2. the Kaplan–Meier median one switch late | **corrected (D14, 2026-12-10):** exact arithmetic in Phase 4's code; every registered median recomputed (`phase4/scripts/km_median_d14.py`, output in each run's `analysis_addenda/km_median_d14/`); every median in these files is the exact one |

Both are dated deviations in `phase3_2/PREREGISTRATION.md`; the December summary and D15's commands
are in [`../december_2026_fixes_and_frontier_run.md`](../december_2026_fixes_and_frontier_run.md).
Below is how each was found and understood, as written on 2026-10-28, when neither was fixed.

Both are in the frozen Phase 3.3 analysis code, which is copied unchanged into Phase 4. The first
was found while writing these files (2026-10-28); the second was found with the Phase 4 run
(2026-10-23) and is explained here in full. At the time neither was fixed: fixing either was a
decision for the investigator, and a correction to registered Phase 3.3 numbers needed a dated
deviation first.

1. **H5's targeted arm was scored with the wrong repaired lexicon in 84 of 100 cells.** The repaired
   lexicon's name (`<lexicon>__h5_targeted_0`) is the same for every model and grammar, so a cache
   kept only the last one prepared, and every model was scored with the targeted repair chosen for
   Llama-3.2-1B-Instruct in `dom`. In the 16 cells where that repair happened to be the model's own,
   targeted beat random in 14 (mean +2.83 reversions saved per changed role); in the other 84, in 29
   (mean −1.02). The registered H5 test was therefore not run as designed. Details:
   [`experiment_code.md` §11.6](experiment_code.md#116-a-defect-found-on-2026-10-28-the-targeted-arm-scored-the-wrong-lexicon).
2. **A rounding fault in the Kaplan–Meier median.** When the survival curve equals exactly 1/2 at a
   switch, floating-point arithmetic can push the median to the next switch: 14 of Phase 3.3's 42
   held-out medians and 6 of Phase 4's 18 moved. The running example's own model is one of them:
   Qwen2.5-Coder-0.5B in `dom`, exactly 1.83 examples, exported as 2.58. Details:
   [`experiment_math.md` §10.10](experiment_math.md#1010-a-floating-point-trap-in-the-median).

---

## What can still change

Two things can still change a number in these files. Nothing else is pending.

1. **D15's re-run on Sol** (about 1–2 A100-hours; it needs Duo, so it is started by hand). It can
   change H5's targeted-arm numbers and the verdict on H5, and nothing else: not H4, not a reversion
   rate, rule effect or Kaplan–Meier median, not Arm B, not the global repair's 48% → 16%, not any
   served-model number. The list, number by number, and what to update afterwards:
   [`experiment_results.md` §12.1](experiment_results.md#121-after-the-d15-re-run-on-sol).
2. **A repeatability rule, if the author adopts one** (for example, leave out every deployment whose
   re-scored margins change sign at more than 5% of sites). It would drop Mistral Large 4, Qwen3.5
   122B-A10B and Qwen3 235B-A22B Instruct, change counts (31 → 28 models; 59 of 62 → 54 of 56) and
   two rows of the paper's Table 5, and change no range in the text:
   [`experiment_results.md` §12.2](experiment_results.md#122-if-the-author-adopts-a-repeatability-rule).

One analysis has not been run and would add, not change, a result: the free-generation comparison of
two sizes of one lab on the sites both models reach.
