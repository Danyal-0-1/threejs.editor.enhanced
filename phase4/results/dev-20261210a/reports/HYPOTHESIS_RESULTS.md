# Hypothesis results — `dev-20261210a`

> **Run** `dev-20261210a` · **stage** DEVELOPMENT · **status** PARTIAL
>
> **Confirmatory evidence is possible only in a held-out run after the development analysis is frozen. These results are not confirmatory.**

> ⚠️ **PARTIAL RUN** — some expected cells are missing, failed or corrupt. Every number below covers completed cells only.

| hypothesis | status in this run |
|---|---|
| H1 familiar beats unfamiliar | established in prior literature; not a contribution and not retested |
| H2 prior × context | **NOT TESTABLE** — no calibrated prior-strength (T) or local-context (A) levels exist; deriving them from outcome margins would be circular (review section 6.3) |
| H4 exact-site prediction | NOT RUN (DEVELOPMENT — not confirmatory) |
| H5 targeted repair | NOT RUN |
| Arm B generation | see hurdle below |


## Arm B hurdle

| family | lexicon | model | reach | rev | valid | acc | n_sites |
|---|---|---|---|---|---|---|---|
| blk | d25s3 | asu-rc/beam-1-0 | 0.559 | 0.089 | 0.703 | 0.459 | 220 |
| blk | d50s3 | asu-rc/beam-1-0 | 0.728 | 0.030 | 0.987 | 0.658 | 272 |
| blk | d75s1a | asu-rc/beam-1-0 | 0.328 | 0.125 | 0.725 | 0.250 | 341 |
| blk | d75s2a | asu-rc/beam-1-0 | 0.246 | 0.155 | 0.950 | 0.200 | 341 |
| blk | d75s3a | asu-rc/beam-1-0 | 0.252 | 0.198 | 0.362 | 0.138 | 341 |
| dom | d25s3 | asu-rc/beam-1-0 | 0.641 | 0.014 | 0.986 | 0.554 | 220 |
| dom | d50s3 | asu-rc/beam-1-0 | 0.456 | 0.032 | 0.908 | 0.382 | 272 |
| dom | d75s1a | asu-rc/beam-1-0 | 0.472 | 0.087 | 0.675 | 0.375 | 341 |
| dom | d75s2a | asu-rc/beam-1-0 | 0.326 | 0.162 | 0.963 | 0.250 | 341 |
| dom | d75s3a | asu-rc/beam-1-0 | 0.540 | 0.005 | 0.975 | 0.475 | 341 |
| blk | d25s3 | asu-rc/devstral2-123b | 0.423 | 0.161 | 0.811 | 0.351 | 220 |
| blk | d50s3 | asu-rc/devstral2-123b | 0.629 | 0.070 | 0.961 | 0.592 | 272 |
| blk | d75s1a | asu-rc/devstral2-123b | 0.217 | 0.203 | 0.975 | 0.200 | 341 |
| blk | d75s2a | asu-rc/devstral2-123b | 0.340 | 0.129 | 0.975 | 0.237 | 341 |
| blk | d75s3a | asu-rc/devstral2-123b | 0.196 | 0.284 | 0.325 | 0.037 | 341 |
| dom | d25s3 | asu-rc/devstral2-123b | 0.573 | 0.056 | 1.000 | 0.500 | 220 |
| dom | d50s3 | asu-rc/devstral2-123b | 0.456 | 0.081 | 1.000 | 0.342 | 272 |
| dom | d75s1a | asu-rc/devstral2-123b | 0.305 | 0.135 | 0.625 | 0.225 | 341 |
| dom | d75s2a | asu-rc/devstral2-123b | 0.311 | 0.208 | 0.975 | 0.200 | 341 |
| dom | d75s3a | asu-rc/devstral2-123b | 0.320 | 0.119 | 0.963 | 0.250 | 341 |
| blk | d25s3 | asu-rc/gpt-oss-120b | 0.005 | 0.000 | 0.000 | 0.000 | 220 |
| blk | d50s3 | asu-rc/gpt-oss-120b | 0.004 | 1.000 | 0.000 | 0.000 | 272 |
| blk | d75s1a | asu-rc/gpt-oss-120b | 0.003 | 0.000 | 0.000 | 0.000 | 341 |
| blk | d75s2a | asu-rc/gpt-oss-120b | 0.000 | — | 0.000 | 0.000 | 341 |
| blk | d75s3a | asu-rc/gpt-oss-120b | 0.000 | — | 0.000 | 0.000 | 341 |
| dom | d25s3 | asu-rc/gpt-oss-120b | 0.000 | — | 0.000 | 0.000 | 220 |
| dom | d50s3 | asu-rc/gpt-oss-120b | 0.000 | — | 0.000 | 0.000 | 272 |
| dom | d75s1a | asu-rc/gpt-oss-120b | 0.000 | — | 0.000 | 0.000 | 341 |
| dom | d75s2a | asu-rc/gpt-oss-120b | 0.000 | — | 0.000 | 0.000 | 341 |
| dom | d75s3a | asu-rc/gpt-oss-120b | 0.000 | — | 0.000 | 0.000 | 341 |
| blk | d25s3 | asu-rc/hy4 | 0.077 | 0.000 | 0.014 | 0.014 | 220 |
| blk | d50s3 | asu-rc/hy4 | 0.096 | 0.000 | 0.013 | 0.013 | 272 |
| blk | d75s1a | asu-rc/hy4 | 0.147 | 0.040 | 0.113 | 0.050 | 341 |
| blk | d75s2a | asu-rc/hy4 | 0.111 | 0.026 | 0.037 | 0.025 | 341 |
| blk | d75s3a | asu-rc/hy4 | 0.208 | 0.070 | 0.075 | 0.062 | 341 |
| dom | d25s3 | asu-rc/hy4 | 0.014 | 0.000 | 0.014 | 0.000 | 220 |
| dom | d50s3 | asu-rc/hy4 | 0.026 | 0.000 | 0.026 | 0.013 | 272 |
| dom | d75s1a | asu-rc/hy4 | 0.079 | 0.111 | 0.075 | 0.062 | 341 |
| dom | d75s2a | asu-rc/hy4 | 0.018 | 0.000 | 0.013 | 0.013 | 341 |
| dom | d75s3a | asu-rc/hy4 | 0.032 | 0.000 | 0.037 | 0.025 | 341 |
| blk | d25s3 | asu-rc/inkling-small | 0.105 | 0.261 | 0.149 | 0.041 | 220 |
| blk | d50s3 | asu-rc/inkling-small | 0.169 | 0.130 | 0.171 | 0.066 | 272 |
| blk | d75s1a | asu-rc/inkling-small | 0.050 | 0.294 | 0.175 | 0.025 | 341 |
| blk | d75s2a | asu-rc/inkling-small | 0.111 | 0.263 | 0.350 | 0.062 | 341 |
| blk | d75s3a | asu-rc/inkling-small | 0.059 | 0.350 | 0.150 | 0.000 | 341 |
| dom | d25s3 | asu-rc/inkling-small | 0.050 | 0.545 | 0.081 | 0.000 | 220 |
| dom | d50s3 | asu-rc/inkling-small | 0.044 | 0.167 | 0.026 | 0.013 | 272 |
| dom | d75s1a | asu-rc/inkling-small | 0.038 | 0.154 | 0.050 | 0.037 | 341 |
| dom | d75s2a | asu-rc/inkling-small | 0.003 | 0.000 | 0.025 | 0.013 | 341 |
| dom | d75s3a | asu-rc/inkling-small | 0.021 | 0.000 | 0.050 | 0.013 | 341 |
| blk | d25s3 | asu-rc/llama4-maverick-17b | 0.300 | 0.288 | 0.581 | 0.243 | 220 |
| blk | d50s3 | asu-rc/llama4-maverick-17b | 0.393 | 0.150 | 0.711 | 0.289 | 272 |
| blk | d75s1a | asu-rc/llama4-maverick-17b | 0.173 | 0.136 | 0.537 | 0.150 | 341 |
| blk | d75s2a | asu-rc/llama4-maverick-17b | 0.126 | 0.233 | 0.738 | 0.087 | 341 |
| blk | d75s3a | asu-rc/llama4-maverick-17b | 0.123 | 0.310 | 0.338 | 0.037 | 341 |
| dom | d25s3 | asu-rc/llama4-maverick-17b | 0.214 | 0.149 | 0.230 | 0.081 | 220 |
| dom | d50s3 | asu-rc/llama4-maverick-17b | 0.232 | 0.238 | 0.842 | 0.132 | 272 |
| dom | d75s1a | asu-rc/llama4-maverick-17b | 0.232 | 0.165 | 0.375 | 0.138 | 341 |
| dom | d75s2a | asu-rc/llama4-maverick-17b | 0.062 | 0.286 | 0.250 | 0.050 | 341 |
| dom | d75s3a | asu-rc/llama4-maverick-17b | 0.126 | 0.186 | 0.562 | 0.138 | 341 |
| blk | d25s3 | asu-rc/mimo-v2-6-pro | 0.536 | 0.110 | 0.703 | 0.486 | 220 |
| blk | d50s3 | asu-rc/mimo-v2-6-pro | 0.765 | 0.019 | 1.000 | 0.724 | 272 |
| blk | d75s1a | asu-rc/mimo-v2-6-pro | 0.314 | 0.112 | 0.963 | 0.250 | 341 |
| blk | d75s2a | asu-rc/mimo-v2-6-pro | 0.531 | 0.055 | 1.000 | 0.425 | 341 |
| blk | d75s3a | asu-rc/mimo-v2-6-pro | 0.229 | 0.128 | 0.362 | 0.075 | 341 |
| dom | d25s3 | asu-rc/mimo-v2-6-pro | 0.482 | 0.057 | 0.986 | 0.365 | 220 |
| dom | d50s3 | asu-rc/mimo-v2-6-pro | 0.445 | 0.033 | 0.947 | 0.368 | 272 |
| dom | d75s1a | asu-rc/mimo-v2-6-pro | 0.367 | 0.072 | 0.613 | 0.325 | 341 |
| dom | d75s2a | asu-rc/mimo-v2-6-pro | 0.513 | 0.057 | 0.950 | 0.350 | 341 |
| dom | d75s3a | asu-rc/mimo-v2-6-pro | 0.466 | 0.044 | 0.975 | 0.400 | 341 |
| blk | d25s3 | asu-rc/minimax-m3 | 0.059 | 0.385 | 0.068 | 0.027 | 220 |
| blk | d50s3 | asu-rc/minimax-m3 | 0.199 | 0.037 | 0.237 | 0.132 | 272 |
| blk | d75s1a | asu-rc/minimax-m3 | 0.056 | 0.526 | 0.212 | 0.013 | 341 |
| blk | d75s2a | asu-rc/minimax-m3 | 0.117 | 0.150 | 0.250 | 0.037 | 341 |
| blk | d75s3a | asu-rc/minimax-m3 | 0.050 | 0.529 | 0.237 | 0.000 | 341 |
| dom | d25s3 | asu-rc/minimax-m3 | 0.023 | 0.200 | 0.027 | 0.027 | 220 |
| dom | d50s3 | asu-rc/minimax-m3 | 0.029 | 0.125 | 0.079 | 0.013 | 272 |
| dom | d75s1a | asu-rc/minimax-m3 | 0.047 | 0.375 | 0.087 | 0.025 | 341 |
| dom | d75s2a | asu-rc/minimax-m3 | 0.029 | 0.300 | 0.100 | 0.037 | 341 |
| dom | d75s3a | asu-rc/minimax-m3 | 0.053 | 0.333 | 0.150 | 0.050 | 341 |
| blk | d25s3 | asu-rc/mistral-large-4 | 0.245 | 0.093 | 0.257 | 0.054 | 220 |
| blk | d50s3 | asu-rc/mistral-large-4 | 0.441 | 0.017 | 0.408 | 0.158 | 272 |
| blk | d75s1a | asu-rc/mistral-large-4 | 0.258 | 0.091 | 0.463 | 0.113 | 341 |
| blk | d75s2a | asu-rc/mistral-large-4 | 0.196 | 0.090 | 0.662 | 0.100 | 341 |
| blk | d75s3a | asu-rc/mistral-large-4 | 0.173 | 0.102 | 0.312 | 0.100 | 341 |
| dom | d25s3 | asu-rc/mistral-large-4 | 0.018 | 0.250 | 0.068 | 0.027 | 220 |
| dom | d50s3 | asu-rc/mistral-large-4 | 0.051 | 0.071 | 0.118 | 0.013 | 272 |
| dom | d75s1a | asu-rc/mistral-large-4 | 0.070 | 0.042 | 0.200 | 0.025 | 341 |
| dom | d75s2a | asu-rc/mistral-large-4 | 0.114 | 0.205 | 0.225 | 0.062 | 341 |
| dom | d75s3a | asu-rc/mistral-large-4 | 0.129 | 0.023 | 0.163 | 0.013 | 341 |
| blk | d25s3 | asu-rc/muse-spark-open | 0.600 | 0.038 | 0.608 | 0.473 | 220 |
| blk | d50s3 | asu-rc/muse-spark-open | 0.812 | 0.014 | 0.974 | 0.776 | 272 |
| blk | d75s1a | asu-rc/muse-spark-open | 0.340 | 0.138 | 0.875 | 0.312 | 341 |
| blk | d75s2a | asu-rc/muse-spark-open | 0.499 | 0.076 | 1.000 | 0.388 | 341 |
| blk | d75s3a | asu-rc/muse-spark-open | 0.340 | 0.216 | 0.375 | 0.125 | 341 |
| dom | d25s3 | asu-rc/muse-spark-open | 0.564 | 0.024 | 1.000 | 0.514 | 220 |
| dom | d50s3 | asu-rc/muse-spark-open | 0.507 | 0.065 | 1.000 | 0.421 | 272 |
| dom | d75s1a | asu-rc/muse-spark-open | 0.378 | 0.101 | 0.675 | 0.287 | 341 |
| dom | d75s2a | asu-rc/muse-spark-open | 0.630 | 0.093 | 0.963 | 0.487 | 341 |
| dom | d75s3a | asu-rc/muse-spark-open | 0.513 | 0.057 | 0.988 | 0.388 | 341 |
