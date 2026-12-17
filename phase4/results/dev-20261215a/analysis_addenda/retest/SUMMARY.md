# Re-scoring a sample of dev-20261215a's Arm A sites (2026-12-16)

300 sites of the `rule` condition per served model, drawn with seed 20261023 (`random.Random(f'{seed}/{model}')`), rebuilt by the pipeline and scored again by the same pinned deployment. Rows: `retest_2026-12-16.csv`.

| model | sites | same to the bit | median abs. change | 95th pct | max | sign changed | of those within 0.1 nat |
|---|---:|---:|---:|---:|---:|---:|---:|
| asu-rc/glm-5-2 | 300 | 300 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 |
| asu-rc/glm-5-3-flash | 300 | 298 | 0.0000 | 0.0000 | 0.3717 | 0 | 0 |
| asu-rc/hy4-flash | 300 | 297 | 0.0000 | 0.0000 | 0.0347 | 0 | 0 |
| asu-rc/mimo-v2-6-flash | 300 | 300 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 |
| asu-rc/llama4-scout-17b | 300 | 300 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 |
| asu-rc/inkling2-small | 300 | 296 | 0.0000 | 0.0000 | 0.2548 | 0 | 0 |
| asu-rc/inkling2-mini | 300 | 300 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 |
| asu-rc/qwen3-235b-a22b-instruct-2507 | 300 | 77 | 0.1138 | 0.7768 | 1.7993 | 18 | 6 |
| asu-rc/qwen3-235b-a22b-thinking-2507 | 300 | 66 | 0.1246 | 0.4858 | 0.8943 | 12 | 4 |
| asu-rc/qwen3-30b-a3b-instruct-2507 | 300 | 276 | 0.0000 | 0.0991 | 0.7500 | 1 | 0 |
| asu-rc/qwen3-30b-a3b-thinking-2507 | 300 | 248 | 0.0000 | 0.1250 | 0.6250 | 2 | 1 |
| asu-rc/qwen4-35b-a3b | 300 | 300 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 |
