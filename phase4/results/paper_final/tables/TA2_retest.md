# Table A2. Re-scoring a random sample of Arm A sites (rule condition) through the API

From the re-tests `dev-20261023a/retest_2026-10-24.csv`, `dev-20261210a/retest_2026-12-11.csv`, `dev-20261215a/retest_2026-12-16.csv` (analysis_addenda/retest/, tools/retest_api.py): the same request to the same pinned deployment, sent again. The changes come from the server: batching with other users' requests, or differences the API does not show.

| model | sites | same_to_the_bit | median_abs_change | p95_abs_change | max_abs_change | sign_changed | sign_changed_share | sign_changed_within_0_1_nat |
|---|---|---|---|---|---|---|---|---|
| OLMo 3 7B Instruct | 300 | 150 | 0.0000 | 0.3745 | 0.8125 | 1 | 0.0033 | 1 |
| OLMo 3 32B Instruct | 300 | 293 | 0.0000 | 0.0000 | 0.4484 | 0 | 0.0000 | 0 |
| OLMo 3 32B Think | 300 | 299 | 0.0000 | 0.0000 | 0.0166 | 0 | 0.0000 | 0 |
| Qwen3-Coder 30B-A3B Instruct | 300 | 300 | 0.0000 | 0.0000 | 0.0000 | 0 | 0.0000 | 0 |
| Qwen3.5 27B | 300 | 288 | 0.0000 | 0.0000 | 0.6250 | 0 | 0.0000 | 0 |
| Qwen3.5 122B-A10B | 300 | 27 | 0.2028 | 0.7387 | 1.2445 | 20 | 0.0667 | 7 |
| Qwen3.5 397B-A17B | 300 | 300 | 0.0000 | 0.0000 | 0.0000 | 0 | 0.0000 | 0 |
| Gemma 4 31B | 300 | 140 | 0.1145 | 3.7544 | 10.6886 | 14 | 0.0467 | 0 |
| DeepSeek-V4.1-Flash | 300 | 264 | 0.0000 | 0.1982 | 0.6848 | 4 | 0.0133 | 1 |
| Llama 4 Scout | 300 | 300 | 0.0000 | 0.0000 | 0.0000 | 0 | 0.0000 | 0 |
| Llama 4 Maverick | 300 | 300 | 0.0000 | 0.0000 | 0.0000 | 0 | 0.0000 | 0 |
| Muse Spark Open | 300 | 217 | 0.0000 | 0.1888 | 2.2377 | 5 | 0.0167 | 4 |
| Mistral Large 4 | 300 | 231 | 0.0000 | 22.4835 | 43.6790 | 37 | 0.1233 | 0 |
| Devstral 2 123B | 300 | 98 | 0.0753 | 0.3750 | 0.5624 | 13 | 0.0433 | 6 |
| gpt-oss-120b | 300 | 146 | 0.0310 | 0.6267 | 2.1499 | 5 | 0.0167 | 1 |
| GLM-5.3-Flash | 300 | 298 | 0.0000 | 0.0000 | 0.3717 | 0 | 0.0000 | 0 |
| GLM-5.2 | 300 | 300 | 0.0000 | 0.0000 | 0.0000 | 0 | 0.0000 | 0 |
| MiniMax-M3 | 300 | 300 | 0.0000 | 0.0000 | 0.0000 | 0 | 0.0000 | 0 |
| MiMo-V2.6-Flash | 300 | 300 | 0.0000 | 0.0000 | 0.0000 | 0 | 0.0000 | 0 |
| MiMo-V2.6-Pro | 300 | 300 | 0.0000 | 0.0000 | 0.0000 | 0 | 0.0000 | 0 |
| Hy4-Flash | 300 | 297 | 0.0000 | 0.0000 | 0.0347 | 0 | 0.0000 | 0 |
| Hy4 | 300 | 300 | 0.0000 | 0.0000 | 0.0000 | 0 | 0.0000 | 0 |
| Beam-1.0 | 300 | 300 | 0.0000 | 0.0000 | 0.0000 | 0 | 0.0000 | 0 |
| Inkling-Small | 300 | 298 | 0.0000 | 0.0000 | 0.8376 | 1 | 0.0033 | 0 |
| Qwen3 30B-A3B Instruct | 300 | 276 | 0.0000 | 0.0991 | 0.7500 | 1 | 0.0033 | 0 |
| Qwen3 30B-A3B Thinking | 300 | 248 | 0.0000 | 0.1250 | 0.6250 | 2 | 0.0067 | 1 |
| Qwen3 235B-A22B Instruct | 300 | 77 | 0.1138 | 0.7768 | 1.7993 | 18 | 0.0600 | 6 |
| Qwen3 235B-A22B Thinking | 300 | 66 | 0.1246 | 0.4858 | 0.8943 | 12 | 0.0400 | 4 |
| Inkling 2 Mini | 300 | 300 | 0.0000 | 0.0000 | 0.0000 | 0 | 0.0000 | 0 |
| Inkling 2 Small | 300 | 296 | 0.0000 | 0.0000 | 0.2548 | 0 | 0.0000 | 0 |
| Qwen4 35B-A3B | 300 | 300 | 0.0000 | 0.0000 | 0.0000 | 0 | 0.0000 | 0 |
