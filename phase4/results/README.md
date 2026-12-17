# Phase 4 results

Phase 4's results root (`P4_RESULTS_ROOT`). These runs were made on the laptop: the models are
served by the ASU RC LLM API, so they need the network, not a GPU.

| folder | what | status |
|---|---|---|
| `smoke-20261023a/` | the smoke test of the API path: OLMo 3 7B Instruct on `dom` × `d50s1`, 12 Arm A and 6 ladder sites | COMPLETE |
| `dev-20261023a/` | **Phase 4's first development run (exploratory):** nine served models on exactly the cells of Phase 3.3's held-out run (both grammars × its five held-out lexicons, every site) | COMPLETE: 1,998 of 1,998 cells; `validate` VALID; figures and a re-scored sample in `analysis_addenda/`; Kaplan–Meier medians corrected (D14) in `analysis_addenda/km_median_d14/`, figures with them in `paper_figures_d14/` |
| `dev-20261210a/` | **Phase 4's second development run (exploratory):** ten frontier served models (117B to about 1T) on the same cells. See its [`README.md`](dev-20261210a/README.md) | COMPLETE 2026-12-10, with two exceptions left out by name: GLM-5.3 stopped (2 of 222 cells; its deployment did not answer in time) and Muse Spark Open's ladder (its deployment drops log-probabilities past 1,024 tokens). Finished by `bash phase4/scripts/finalize_served_results.sh` (export, fertility, a re-scored sample in `analysis_addenda/retest/`) |
| `dev-20261215a/` | **Phase 4's third development run (exploratory):** twelve served models chosen for comparisons: two sizes from one lab (GLM-5.3-Flash and GLM-5.2, Hy4-Flash, MiMo-V2.6-Flash, Llama 4 Scout, Inkling 2 Mini and Small, Qwen3 30B-A3B and 235B-A22B), the instruct and thinking versions of the same Qwen3 weights, and Qwen4 35B-A3B; the same cells. See its [`README.md`](dev-20261215a/README.md) | COMPLETE 2026-12-16: 2,664 of 2,664 cells, nothing left out; `validate` VALID. Finished by `bash phase4/scripts/finalize_paper_results.sh` (fertility, export, a re-scored sample in `analysis_addenda/retest/`) |
| `paper_final/` | **the results the paper is written from:** all 31 served models of the three runs beside Phase 3.3's ten instruct models: four figures drawn at the printed ACL size, ten LaTeX tables, every number as CSV and Markdown, captions, provenance (made by `finalize_paper_results.sh`; open `README.md` and `CAPTIONS.md` first) | 2026-12-16 |
| `paper_figures_served/` | the first two runs' figures and tables (19 served models), as they were on 2026-12-10: kept as the record; superseded by `paper_final/` | 2026-12-10 |
| `model_pins.json` | the deployment that answered for each served model (`<served name>@<system_fingerprint>`), at the start of the run | |
| `restore_large_files.sh` | restores the files stored gzipped (below) | |

**Read first:** [`explanations/phase4/writing/phase4_10_final_results_for_writing.md`](../../explanations/phase4/writing/phase4_10_final_results_for_writing.md)
(all three served runs together, the pairs, and where each result is for the paper). Every number,
model by model, and what each one means:
[`explanations/phase4/research_in_depth/experiment_results.md`](../../explanations/phase4/research_in_depth/experiment_results.md).
Each run as explained at the time (archived):
[`09_frontier_run_results.md`](../../archive/phase4_api_models_results_explained/09_frontier_run_results.md) (the frontier run) and
[`00_complete_results.md`](../../archive/phase4_api_models_results_explained/00_complete_results.md)
(the first run in detail). The final figures and tables are in `paper_final/` (open `CAPTIONS.md` there
first); the first run's own are in `dev-20261023a/analysis_addenda/paper_figures/`.

**What is never here:** the API key (it stays in `~/.config/asu-rc/llm_api_key`), weights, or
tokens.

## Files stored gzipped

Three files are over GitHub's 100 MB limit. Each is committed gzipped (`gzip -9 -n`), with the SHA-256
of both forms in the run's `LARGE_FILES.sha256`, and the original is ignored by git (the run's
`.gitignore`), as Phase 3.3 does:

| file | size | stored as |
|---|---:|---|
| `dev-20261023a/merged/arm_a.jsonl` | 105.9 MiB | `arm_a.jsonl.gz`, 5.7 MiB |
| `dev-20261210a/merged/arm_a.jsonl` | 118.0 MiB | `arm_a.jsonl.gz`, 6.6 MiB |
| `dev-20261215a/merged/arm_a.jsonl` | 141.8 MiB | `arm_a.jsonl.gz`, 7.8 MiB |

Restore and check them: `bash phase4/results/restore_large_files.sh dev-20261023a` (and `dev-20261210a`, `dev-20261215a`). The figure
script reads `csv/arm_a_long.csv` (43.6 MiB, the same 81,810 rows), so only a re-export or a
re-test needs the restored file.
