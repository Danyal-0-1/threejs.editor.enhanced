# Phase 4 results

Phase 4's results root (`P4_RESULTS_ROOT`). These runs were made on the laptop: the models are
served by the ASU RC LLM API, so they need the network, not a GPU.

| folder | what | status |
|---|---|---|
| `smoke-20261023a/` | the smoke test of the API path: OLMo 3 7B Instruct on `dom` × `d50s1`, 12 Arm A and 6 ladder sites | COMPLETE |
| `dev-20261023a/` | **Phase 4's first development run (exploratory):** nine served models on exactly the cells of Phase 3.3's held-out run (both grammars × its five held-out lexicons, every site) | COMPLETE: 1,998 of 1,998 cells; `validate` VALID; figures and a re-scored sample in `analysis_addenda/`; Kaplan–Meier medians corrected (D14) in `analysis_addenda/km_median_d14/`, figures with them in `paper_figures_d14/` |
| `dev-20261210a/` | **Phase 4's second development run (exploratory):** ten frontier served models (117B to about 1T) on the same cells. See its [`README.md`](dev-20261210a/README.md) | COMPLETE 2026-12-10, with two exceptions left out by name: GLM-5.3 stopped (2 of 222 cells; its deployment did not answer in time) and Muse Spark Open's ladder (its deployment drops log-probabilities past 1,024 tokens). Finished by `bash phase4/scripts/finalize_served_results.sh` (export, fertility, a re-scored sample in `analysis_addenda/retest/`) |
| `paper_figures_served/` | every served model of both runs (19) beside Phase 3.3's ten instruct models: the paper's served-model figures and tables (made by the finalize script; open `CAPTIONS.md` first) | 2026-12-10 |
| `model_pins.json` | the deployment that answered for each served model (`<served name>@<system_fingerprint>`), at the start of the run | |
| `restore_large_files.sh` | restores the files stored gzipped (below) | |

**Read first:** [`explanations/phase4/api_models_results_explained/09_frontier_run_results.md`](../../explanations/phase4/api_models_results_explained/09_frontier_run_results.md)
(both served runs together), then [`00_complete_results.md`](../../explanations/phase4/api_models_results_explained/00_complete_results.md)
(the first run in detail). The figures and their tables for both runs are in `paper_figures_served/`
(open `CAPTIONS.md` there first); the first run's own are in `dev-20261023a/analysis_addenda/paper_figures/`.

**What is never here:** the API key (it stays in `~/.config/asu-rc/llm_api_key`), weights, or
tokens.

## Files stored gzipped

Two files are over GitHub's 100 MB limit. Each is committed gzipped (`gzip -9 -n`), with the SHA-256
of both forms in the run's `LARGE_FILES.sha256`, and the original is ignored by git (the run's
`.gitignore`), as Phase 3.3 does:

| file | size | stored as |
|---|---:|---|
| `dev-20261023a/merged/arm_a.jsonl` | 105.9 MiB | `arm_a.jsonl.gz`, 5.7 MiB |
| `dev-20261210a/merged/arm_a.jsonl` | 118.0 MiB | `arm_a.jsonl.gz`, 6.6 MiB |

Restore and check them: `bash phase4/results/restore_large_files.sh dev-20261023a` (and `dev-20261210a`). The figure
script reads `csv/arm_a_long.csv` (43.6 MiB, the same 81,810 rows), so only a re-export or a
re-test needs the restored file.
