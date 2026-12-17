# Explanations

Every document that explains the research is here: the theory, the mathematics, code
walk-throughs, retype plans, glossaries, knowledge checks and results. The code they explain
stays where it runs (the last table below).

- **Organized by phase.** Each folder keeps the name it had before the move of 2026-10-22, so a
  reference such as "`heldout_results_explained/08` §1" still names the right document. On
  2026-12-17 three folders changed: `research_in_depth/` moved into `phase4/`, the served-model
  explanations were merged into it (originals archived), and the files for writing the paper were
  gathered in `phase4/writing/`.
- **Old paths:** [`../MOVES.md`](../MOVES.md) gives the old path of every file.
- **The map of the whole repository:** [`../START_HERE.md`](../START_HERE.md).

---

## Three ways to read

### A. The current results, and the paper

1. [`phase3_3/sol_experiment_explained/EXPERIMENT_IN_ONE_FILE.md`](phase3_3/sol_experiment_explained/EXPERIMENT_IN_ONE_FILE.md):
   the hypotheses, the design, the math and one site traced through the code.
2. [`phase4/research_in_depth/experiment_results.md`](phase4/research_in_depth/experiment_results.md):
   **every result, final (2026-12-16)**: Phase 3.3's preregistered run and the 31 served models,
   model by model, with what can still change.
3. [`phase4/research_in_depth/`](phase4/research_in_depth/README.md): what the results mean and how
   each number is computed (theory, mathematics, code, pipeline).
4. [`phase4/writing/`](phase4/writing/README.md): **for writing the paper**: the final results for
   writing, how strong each claim is, the paper's plan, the literature review.
5. What was corrected after the results: [`phase4/fixes_before_phase4/`](phase4/fixes_before_phase4/README.md)
   (October) and [`phase4/december_2026_fixes_and_frontier_run.md`](phase4/december_2026_fixes_and_frontier_run.md)
   (D14, D15, and the commands for D15's re-run on Sol).

Phase 3.3's results as reported in October are in
[`phase3_3/heldout_results_explained/00_complete_results.md`](phase3_3/heldout_results_explained/00_complete_results.md)
and its companions (01–05, 07, 08, 10).

### B. The whole project, in the order it was built

| step | read | it explains | its code |
|---|---|---|---|
| 0 | [`background/`](background/) | why the hypotheses were ordered as they were, and the brief the literature review answered (the review itself is now in [`phase4/writing/`](phase4/writing/README.md)) | — |
| 1 | [`phase1/phase1.md`](phase1/phase1.md) | the 3DOM language, formalised as a grammar | [`grammar_and_3DOM_client/`](../grammar_and_3DOM_client/) |
| 2 | [`phase2/phase2.md`](phase2/phase2.md) | the alien-syntax transpiler: one language, many spellings | [`alien_syntax/`](../alien_syntax/), [`run/`](../run/) |
| 3 | [`phase3/phase3_explained/`](phase3/phase3_explained/00_complete_phase3_guide.md) | collision sites, the scorer, risk and repair | [`phase3/src/phase3/`](../phase3/src/phase3/) |
| 3.2 | [`phase3_2/phase3_2_explained/`](phase3_2/phase3_2_explained/00_complete_phase3_2_guide.md) | new materials, a second grammar, first-divergent-token margins | [`phase3_2/src/phase3_2/`](../phase3_2/src/phase3_2/) |
| 3.3, design | [`phase3_3/sol_experiment_explained/`](phase3_3/sol_experiment_explained/00_complete_guide.md) | the preregistered pipeline built for ASU Sol | [`phase3_2/sol/`](../phase3_2/sol/) |
| 3.3, results | [`phase3_3/heldout_results_explained/`](phase3_3/heldout_results_explained/00_complete_results.md) | the held-out results: 21 models, two grammars (as reported in October) | [`phase3_2/sol/scripts/`](../phase3_2/sol/scripts/) (analysis) |
| 4 | [`phase4/fixes_before_phase4/`](phase4/fixes_before_phase4/README.md) | every fix made before Phase 4's new work | [`phase4/code/`](../phase4/code/README.md) (the pipeline), [`phase4/scripts/`](../phase4/scripts/) |
| 4, served models | [`phase4/research_in_depth/`](phase4/research_in_depth/README.md) (merged there on 2026-12-17) | 31 models served by the ASU RC API on Phase 3.3's held-out cells, all exploratory: nine in `dev-20261023a`, ten frontier models (117B to about 1T) in `dev-20261210a`, twelve for within-lab pairs in `dev-20261215a`. The explanations as written run by run (00–09): [`../archive/phase4_api_models_results_explained/`](../archive/phase4_api_models_results_explained/00_complete_results.md) | [`phase4/code/p4/scoring/api.py`](../phase4/code/p4/scoring/api.py), [`phase4/code/tools/`](../phase4/code/tools/) |
| 4, December | [`phase4/december_2026_fixes_and_frontier_run.md`](phase4/december_2026_fixes_and_frontier_run.md) | D14 (exact Kaplan–Meier medians), D15 (H5's re-run, registered, pending on Sol), the frontier run | [`phase4/scripts/`](../phase4/scripts/), [`phase4/code/sol/h5fix_d15.sh`](../phase4/code/sol/h5fix_d15.sh) |
| the paper | [`phase4/writing/`](phase4/writing/README.md) | the final results for writing, claim strengths, the paper's plan, the literature review | `papers/acl2027/` (private submodule) |
| all | [`phase4/research_in_depth/`](phase4/research_in_depth/README.md) | the whole research in depth, in both grammar families: theory, results, mathematics, code and pipeline (written 2026-10-28, updated 2026-12-17) | all of the above, through [`phase4/code/`](../phase4/code/README.md) |

Each phase folder from 3 onward follows the same numbering, so you can read one topic across
phases ([By topic](#by-topic), below).

### C. The whole research in depth

[`phase4/research_in_depth/`](phase4/research_in_depth/README.md) explains the research as one
whole, at the depth of Phase 3.3's `experiment_math.md`, with one running example followed through
every experiment in both grammar families. It was written on 2026-10-28 (as
`explanations/research_in_depth/`) and updated on 2026-12-17 with the final results, D14 and D15, and
the 31 served models. Read it to get the fundamental picture; the phase folders then become
reference material.

| file | what it teaches |
|---|---|
| [`README.md`](phase4/research_in_depth/README.md) | the research on one page, the pipeline in one picture, the running example, the two faults and their corrections, what can still change |
| [`experiment_theory.md`](phase4/research_in_depth/experiment_theory.md) | the question, 3DOM and its two grammars, lexicons, sites, Arm A, the ladder, Arm B, H4, H5, H2, the confirmatory design, threats, results, the 31 served models, the literature |
| [`experiment_results.md`](phase4/research_in_depth/experiment_results.md) | every result, final, model by model, with its interval; what can still change; superseded numbers |
| [`experiment_math.md`](phase4/research_in_depth/experiment_math.md) | every equation with real numbers in both families, the served-model arithmetic, D14 and D15 (revised from Phase 3.3's, which stays unchanged) |
| [`experiment_code.md`](phase4/research_in_depth/experiment_code.md) | what every function computes, step by step, for each experiment; the defect history; a retype plan for the served-model path |
| [`experiment_pipeline.md`](phase4/research_in_depth/experiment_pipeline.md) | configurations, the split, freeze and unlock, storage, Sol, the API path and the three served runs, the export, the scripts after a run, the tests |

---

## By topic

| topic | Phase 3 | Phase 3.2 | Phase 3.3, design | Phase 3.3, results | research in depth (with Phase 4) |
|---|---|---|---|---|---|
| **the whole phase in one place** | [00](phase3/phase3_explained/00_complete_phase3_guide.md) | [00](phase3_2/phase3_2_explained/00_complete_phase3_2_guide.md) | [00](phase3_3/sol_experiment_explained/00_complete_guide.md), [in one file](phase3_3/sol_experiment_explained/EXPERIMENT_IN_ONE_FILE.md) | [00](phase3_3/heldout_results_explained/00_complete_results.md) | [README](phase4/research_in_depth/README.md) |
| **every result, final** | — | — | — | [00](phase3_3/heldout_results_explained/00_complete_results.md) (October) | [results](phase4/research_in_depth/experiment_results.md) |
| **theory** | [01](phase3/phase3_explained/01_theory_and_research_design.md) | [01](phase3_2/phase3_2_explained/01_theory_and_research_design.md) | [01](phase3_3/sol_experiment_explained/01_theory_and_research_design.md) | [01](phase3_3/heldout_results_explained/01_theory.md) | [theory](phase4/research_in_depth/experiment_theory.md); served models: [§16](phase4/research_in_depth/experiment_theory.md#16-phase-4-newer-and-larger-models-served-by-an-api) |
| **mathematics and statistics** | [02](phase3/phase3_explained/02_mathematics_and_statistics.md), [equations (PDF)](phase3/phase3_explained/phase3_delta_full_equations.pdf) | [02](phase3_2/phase3_2_explained/02_mathematics_and_statistics.md) | [02](phase3_3/sol_experiment_explained/02_mathematics_and_statistics.md), [the full math](phase3_3/sol_experiment_explained/experiment_math.md) | [02](phase3_3/heldout_results_explained/02_mathematics_and_statistics.md) | [math](phase4/research_in_depth/experiment_math.md); served models: [§17](phase4/research_in_depth/experiment_math.md#17-served-models-the-mathematics-of-phase-4) |
| **code and pipeline** | [03](phase3/phase3_explained/03_code_and_pipeline.md) | [03](phase3_2/phase3_2_explained/03_code_and_pipeline.md) | [03](phase3_3/sol_experiment_explained/03_code_and_pipeline.md) | [03](phase3_3/heldout_results_explained/03_code_and_pipeline.md) | [code](phase4/research_in_depth/experiment_code.md), [pipeline](phase4/research_in_depth/experiment_pipeline.md); served models: [pipeline §9](phase4/research_in_depth/experiment_pipeline.md#9-running-served-models-the-api-path) |
| **what to retype, and in what order** | [04](phase3/phase3_explained/04_retyping_and_reading_plan.md) | [04](phase3_2/phase3_2_explained/04_retyping_and_reading_plan.md) | [04](phase3_3/sol_experiment_explained/04_retyping_and_reading_plan.md) | [04](phase3_3/heldout_results_explained/04_retyping_plan.md) | [code §18](phase4/research_in_depth/experiment_code.md#18-retyping-the-served-model-path) (the served-model path, D14, D15) |
| **glossary** | [05](phase3/phase3_explained/05_glossary.md) | [05](phase3_2/phase3_2_explained/05_glossary.md) | [05](phase3_3/sol_experiment_explained/05_glossary.md) | — | [theory §18.2](phase4/research_in_depth/experiment_theory.md#182-compact-glossary), [math §19.2](phase4/research_in_depth/experiment_math.md#192-compact-glossary) |
| **knowledge check** | [06](phase3/phase3_explained/06_knowledge_check.md) | [06](phase3_2/phase3_2_explained/06_knowledge_check.md) | [06](phase3_3/sol_experiment_explained/06_knowledge_check.md) | [07](phase3_3/heldout_results_explained/07_knowledge_check.md) | [theory §18](phase4/research_in_depth/experiment_theory.md#181-check-your-understanding), [math §19](phase4/research_in_depth/experiment_math.md#191-check-your-understanding), [code §19](phase4/research_in_depth/experiment_code.md#19-practice), [pipeline §15](phase4/research_in_depth/experiment_pipeline.md#15-practice) |
| **the picture, in plain images** | — | — | [07](phase3_3/sol_experiment_explained/07_the_picture.md) | [05](phase3_3/heldout_results_explained/05_mental_image.md), [10: people and the brain](phase3_3/heldout_results_explained/10_humans_and_the_brain.md) | [theory §18.4](phase4/research_in_depth/experiment_theory.md#184-the-shortest-mental-model), [§18.5: the served models](phase4/research_in_depth/experiment_theory.md#185-the-served-models-as-a-picture) |
| **defects, changes, superseded numbers** | — | [07: next steps](phase3_2/phase3_2_explained/07_next_steps.md) | [08](phase3_3/sol_experiment_explained/08_changes_defects_and_superseded_numbers.md) | [08](phase3_3/heldout_results_explained/08_issues_and_superseded_numbers.md) | [code §17](phase4/research_in_depth/experiment_code.md#17-the-defect-history-what-each-guard-in-the-code-is-for), [two faults](phase4/research_in_depth/README.md#two-faults-in-the-frozen-analysis-code), [superseded numbers](phase4/research_in_depth/experiment_results.md#13-superseded-numbers) |
| **the paper: claims, plan, literature** | [publications](phase3/phase3_explained/publications/README.md) | — | — | — | [`phase4/writing/`](phase4/writing/README.md); [theory §17](phase4/research_in_depth/experiment_theory.md#17-where-this-sits-in-the-literature) |

**The served-model explanations** (Phase 4, October to December: 00–05, 07–09) were merged into
`phase4/research_in_depth/` on 2026-12-17; the originals are in
[`../archive/phase4_api_models_results_explained/`](../archive/phase4_api_models_results_explained/00_complete_results.md),
and [the research-in-depth README](phase4/research_in_depth/README.md#where-the-served-model-explanations-went)
says where each one's content went.

**Phase 4:** [README](phase4/fixes_before_phase4/README.md) (the index of every fix),
[01](phase4/fixes_before_phase4/01_phase4_step0_fixes.md) (the six fixes of 2026-10-21),
[02](phase4/fixes_before_phase4/02_fixes_during_phase3_3.md) (every fix during Phase 3.3),
[03](phase4/fixes_before_phase4/03_doc_changes_before_after.md) (the before/after of each doc change),
[December](phase4/december_2026_fixes_and_frontier_run.md) (D14, D15, the frontier run).

**Background:**

- [`hypothesis_strength_and_compute_analysis.md`](background/hypothesis_strength_and_compute_analysis.md):
  how strong each hypothesis is, and the compute it needs;
- [`litreture_review_prompt.md`](background/litreture_review_prompt.md): the research background, the
  brief the novelty audit answered (it was `litreture_review_2.md` until the author renamed it);
- [`references.bib`](background/references.bib): the literature review's BibTeX.

The literature review and novelty audit, [`litreture_reveiw_1.md`](phase4/writing/litreture_reveiw_1.md)
(the file name's spelling is the one requested; see its line 6), and the December scan,
[`related_work_update_2026-12.md`](phase4/writing/related_work_update_2026-12.md), moved to
[`phase4/writing/`](phase4/writing/README.md) on 2026-12-17. The first literature file,
`litreture_review.md` (the literature and the venues), was removed by the author in commit `8f9c222f`;
its last version: `git show 8f9c222f^:explanations/background/litreture_review.md`.

---

## Where the code is

The explanations link to the code by file and line. These are the folders they point to.

| phase | code | tests | how it runs |
|---|---|---|---|
| 1 | [`grammar_and_3DOM_client/`](../grammar_and_3DOM_client/) | `grammar_and_3DOM_client/test_tasks.py`, `conformance/` | — |
| 2 | [`alien_syntax/src/`](../alien_syntax/src/) | [`alien_syntax/tests/`](../alien_syntax/tests/) | [`run/run.md`](../run/run.md) |
| 3 | [`phase3/src/phase3/`](../phase3/src/phase3/) (frozen), [`phase3/vendor/`](../phase3/vendor/) (materials) | [`phase3/tests/`](../phase3/tests/) (54) | [`phase3/README.md`](../phase3/README.md) |
| 3.2 | [`phase3_2/src/phase3_2/`](../phase3_2/src/phase3_2/) (frozen) | [`phase3_2/tests/`](../phase3_2/tests/) (36) | [`phase3_2/README.md`](../phase3_2/README.md) |
| 3.3 | [`phase3_2/sol/src/p33/`](../phase3_2/sol/src/p33/) (frozen), [`phase3_2/sol/scripts/`](../phase3_2/sol/scripts/) | [`phase3_2/sol/tests/`](../phase3_2/sol/tests/) (147) | [`phase3_2/sol/README.md`](../phase3_2/sol/README.md) (the Sol runbook) |
| 4 | [`phase4/code/p4/`](../phase4/code/p4/__init__.py) (a verified copy of all of the above, one folder per stage), [`phase4/scripts/`](../phase4/scripts/) | [`phase4/code/tests/`](../phase4/code/tests/), [`phase4/tests/`](../phase4/tests/) (6) | [`phase4/code/README.md`](../phase4/code/README.md) |

"Frozen" means the development freeze of 2026-10-07 records the file by its path: it is never
edited or moved ([`../START_HERE.md`](../START_HERE.md) explains why).
