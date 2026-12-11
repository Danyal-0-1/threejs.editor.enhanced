# Re-scoring a sample of dev-20261210a's Arm A sites (2026-12-11)

300 sites of the `rule` condition per served model, drawn with seed 20261023 (`random.Random(f'{seed}/{model}')`), rebuilt by the pipeline and scored again by the same pinned deployment. Rows: `retest_2026-12-11.csv`.

| model | sites | same to the bit | median abs. change | 95th pct | max | sign changed | of those within 0.1 nat |
|---|---:|---:|---:|---:|---:|---:|---:|
| asu-rc/mistral-large-4 | 300 | 231 | 0.0000 | 22.4835 | 43.6790 | 37 | 0 |
| asu-rc/mimo-v2-6-pro | 300 | 300 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 |
| asu-rc/muse-spark-open | 300 | 217 | 0.0000 | 0.1888 | 2.2377 | 5 | 4 |
| asu-rc/hy4 | 300 | 300 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 |
| asu-rc/beam-1-0 | 300 | 300 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 |
| asu-rc/minimax-m3 | 300 | 300 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 |
| asu-rc/llama4-maverick-17b | 300 | 300 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 |
| asu-rc/inkling-small | 300 | 298 | 0.0000 | 0.0000 | 0.8376 | 1 | 0 |
| asu-rc/devstral2-123b | 300 | 98 | 0.0753 | 0.3750 | 0.5624 | 13 | 6 |
| asu-rc/gpt-oss-120b | 300 | 146 | 0.0310 | 0.6267 | 2.1499 | 5 | 1 |
