# configs/ — what a run scores

A run config names its models, lexicons and grammar families, its site limits and its seeds.
`run.py dev init --config <file>` starts a run from one.

| file | what it is |
|---|---|
| [`smoke.json`](smoke.json) | **Phase 4's smoke test:** one model on one development cell (`dom` × `d50s1`). `sol/jobs/smoke.slurm` uses it |
| [`dev_api.json`](dev_api.json) | **Phase 4's first development run** (2026-10-23, exploratory): nine models served by the ASU RC API, on exactly the cells of Phase 3.3's held-out run, with its settings and seeds |
| [`dev_api_frontier.json`](dev_api_frontier.json) | **Phase 4's second development run** (2026-12-10, exploratory): eleven frontier models served by the ASU RC API (117B to about 1T parameters), on the same cells and settings as `dev_api.json`. GLM-5.3 was stopped (its deployment did not answer in time) |
| [`dev_api_pairs.json`](dev_api_pairs.json) | **Phase 4's third development run** (2026-12-15, exploratory): twelve served models chosen to add comparisons rather than rows: a smaller model of a lab already scored (Hy4-Flash, MiMo-V2.6-Flash, Llama 4 Scout, GLM-5.3-Flash beside GLM-5.2), both sizes of two labs (Inkling 2 Mini and Small; Qwen3 30B-A3B and 235B-A22B), the instruct and thinking members of the same Qwen3 weights, and Qwen4 35B-A3B. The same cells and settings as `dev_api_frontier.json` (only `models` and `note` differ) |
| [`dev_h5fix_d15.json`](dev_h5fix_d15.json) | **Deviation D15**: Phase 3.3's held-out config with `h5.arms = ["targeted"]`, to score H5's targeted arm again with each model's own repair. Run on Sol with `sol/h5fix_d15.sh` |
| [`smoke_api.json`](smoke_api.json) | the smoke test of the API path: one served model on one development cell |
| [`phase3_3/`](phase3_3/) | **Phase 3.3's four configs** (`dev`, `heldout`, `smoke`, `local_smoke`), kept as a record. The tests use them under Phase 3.3's design (`tests/phase3_3_design.py`). Under Phase 4's split, `heldout.json` is refused, because nothing is held out yet |
| [`voyager/`](voyager/) | made by `tools/voyager_models.py`: the ASU RC API's model list and what each model can measure. On 2026-10-22: 52 models, of which 36 serve both arms (see [`../VOYAGER.md`](../VOYAGER.md)) |

Phase 4's own development and held-out configs are written together with its preregistration
(`phase4/PREREGISTRATION.md`, §2). Every cell they name must be allowed by
`p4/governance/splits.py` for their stage, and `tests/test_prereg_env.py` checks that.
