# Run summary — `dev-20261210a`

> **Run** `dev-20261210a` · **stage** DEVELOPMENT · **status** PARTIAL
>
> **Confirmatory evidence is possible only in a held-out run after the development analysis is frozen. These results are not confirmatory.**

> ⚠️ **PARTIAL RUN** — some expected cells are missing, failed or corrupt. Every number below covers completed cells only.

## Completeness (`run_completeness.csv`)

| experiment | status | n_expected_cells | done | missing | failed | corrupt | duplicates_dropped |
|---|---|---|---|---|---|---|---|
| arm_a | PARTIAL | 1782 | 1622 | 160 | 0 | 0 | 0 |
| primary | PARTIAL | 440 | 390 | 40 | 10 | 0 | 0 |
| armb | PARTIAL | 220 | 200 | 20 | 0 | 0 | 0 |
| h5 | NOT RUN |  |  |  |  |  |  |

## Headline numbers (from the CSVs; see stage banner)

**Reversion with the token table present** (`rule_effect.csv`, record_type=reversion)

| family | lexicon | model | rate | ci | n_rows | n_templates |
|---|---|---|---|---|---|---|
| blk | d25s3 | asu-rc/beam-1-0 | 0.450 | [0.385, 0.515] | 220 | 74 |
| blk | d50s3 | asu-rc/beam-1-0 | 0.452 | [0.393, 0.514] | 272 | 76 |
| blk | d75s1a | asu-rc/beam-1-0 | 0.455 | [0.400, 0.508] | 341 | 80 |
| blk | d75s2a | asu-rc/beam-1-0 | 0.478 | [0.433, 0.523] | 341 | 80 |
| blk | d75s3a | asu-rc/beam-1-0 | 0.419 | [0.367, 0.471] | 341 | 80 |
| dom | d25s3 | asu-rc/beam-1-0 | 0.477 | [0.409, 0.541] | 220 | 74 |
| dom | d50s3 | asu-rc/beam-1-0 | 0.471 | [0.412, 0.531] | 272 | 76 |
| dom | d75s1a | asu-rc/beam-1-0 | 0.437 | [0.384, 0.491] | 341 | 80 |
| dom | d75s2a | asu-rc/beam-1-0 | 0.507 | [0.452, 0.564] | 341 | 80 |
| dom | d75s3a | asu-rc/beam-1-0 | 0.440 | [0.381, 0.497] | 341 | 80 |
| blk | d25s3 | asu-rc/devstral2-123b | 0.386 | [0.340, 0.437] | 220 | 74 |
| blk | d50s3 | asu-rc/devstral2-123b | 0.463 | [0.411, 0.518] | 272 | 76 |
| blk | d75s1a | asu-rc/devstral2-123b | 0.452 | [0.406, 0.499] | 341 | 80 |
| blk | d75s2a | asu-rc/devstral2-123b | 0.416 | [0.364, 0.466] | 341 | 80 |
| blk | d75s3a | asu-rc/devstral2-123b | 0.455 | [0.406, 0.502] | 341 | 80 |
| dom | d25s3 | asu-rc/devstral2-123b | 0.436 | [0.389, 0.484] | 220 | 74 |
| dom | d50s3 | asu-rc/devstral2-123b | 0.445 | [0.391, 0.496] | 272 | 76 |
| dom | d75s1a | asu-rc/devstral2-123b | 0.460 | [0.414, 0.507] | 341 | 80 |
| dom | d75s2a | asu-rc/devstral2-123b | 0.431 | [0.396, 0.467] | 341 | 80 |
| dom | d75s3a | asu-rc/devstral2-123b | 0.487 | [0.436, 0.539] | 341 | 80 |
| blk | d25s3 | asu-rc/glm-5-3 | 0.516 | [0.431, 0.605] | 128 | 56 |
| blk | d25s3 | asu-rc/gpt-oss-120b | 0.500 | [0.438, 0.558] | 220 | 74 |
| blk | d50s3 | asu-rc/gpt-oss-120b | 0.467 | [0.426, 0.509] | 272 | 76 |
| blk | d75s1a | asu-rc/gpt-oss-120b | 0.528 | [0.483, 0.574] | 341 | 80 |
| blk | d75s2a | asu-rc/gpt-oss-120b | 0.490 | [0.436, 0.540] | 341 | 80 |
| blk | d75s3a | asu-rc/gpt-oss-120b | 0.545 | [0.500, 0.588] | 341 | 80 |
| dom | d25s3 | asu-rc/gpt-oss-120b | 0.541 | [0.478, 0.604] | 220 | 74 |
| dom | d50s3 | asu-rc/gpt-oss-120b | 0.504 | [0.459, 0.546] | 272 | 76 |
| dom | d75s1a | asu-rc/gpt-oss-120b | 0.516 | [0.475, 0.559] | 341 | 80 |
| dom | d75s2a | asu-rc/gpt-oss-120b | 0.463 | [0.414, 0.514] | 341 | 80 |
| dom | d75s3a | asu-rc/gpt-oss-120b | 0.510 | [0.465, 0.559] | 341 | 80 |
| blk | d25s3 | asu-rc/hy4 | 0.455 | [0.388, 0.517] | 220 | 74 |
| blk | d50s3 | asu-rc/hy4 | 0.456 | [0.398, 0.513] | 272 | 76 |
| blk | d75s1a | asu-rc/hy4 | 0.446 | [0.396, 0.497] | 341 | 80 |
| blk | d75s2a | asu-rc/hy4 | 0.419 | [0.367, 0.470] | 341 | 80 |
| blk | d75s3a | asu-rc/hy4 | 0.437 | [0.376, 0.497] | 341 | 80 |
| dom | d25s3 | asu-rc/hy4 | 0.414 | [0.347, 0.478] | 220 | 74 |
| dom | d50s3 | asu-rc/hy4 | 0.434 | [0.373, 0.491] | 272 | 76 |
| dom | d75s1a | asu-rc/hy4 | 0.408 | [0.358, 0.456] | 341 | 80 |
| dom | d75s2a | asu-rc/hy4 | 0.408 | [0.352, 0.461] | 341 | 80 |
| dom | d75s3a | asu-rc/hy4 | 0.434 | [0.379, 0.486] | 341 | 80 |
| blk | d25s3 | asu-rc/inkling-small | 0.445 | [0.397, 0.491] | 220 | 74 |
| blk | d50s3 | asu-rc/inkling-small | 0.426 | [0.379, 0.474] | 272 | 76 |
| blk | d75s1a | asu-rc/inkling-small | 0.463 | [0.412, 0.509] | 341 | 80 |
| blk | d75s2a | asu-rc/inkling-small | 0.437 | [0.393, 0.477] | 341 | 80 |
| blk | d75s3a | asu-rc/inkling-small | 0.411 | [0.361, 0.459] | 341 | 80 |
| dom | d25s3 | asu-rc/inkling-small | 0.473 | [0.415, 0.534] | 220 | 74 |
| dom | d50s3 | asu-rc/inkling-small | 0.456 | [0.398, 0.516] | 272 | 76 |
| dom | d75s1a | asu-rc/inkling-small | 0.501 | [0.448, 0.552] | 341 | 80 |
| dom | d75s2a | asu-rc/inkling-small | 0.469 | [0.418, 0.523] | 341 | 80 |
| dom | d75s3a | asu-rc/inkling-small | 0.487 | [0.430, 0.542] | 341 | 80 |
| blk | d25s3 | asu-rc/llama4-maverick-17b | 0.450 | [0.389, 0.510] | 220 | 74 |
| blk | d50s3 | asu-rc/llama4-maverick-17b | 0.460 | [0.396, 0.517] | 272 | 76 |
| blk | d75s1a | asu-rc/llama4-maverick-17b | 0.466 | [0.411, 0.521] | 341 | 80 |
| blk | d75s2a | asu-rc/llama4-maverick-17b | 0.463 | [0.409, 0.514] | 341 | 80 |
| blk | d75s3a | asu-rc/llama4-maverick-17b | 0.443 | [0.390, 0.493] | 341 | 80 |
| dom | d25s3 | asu-rc/llama4-maverick-17b | 0.405 | [0.340, 0.471] | 220 | 74 |
| dom | d50s3 | asu-rc/llama4-maverick-17b | 0.375 | [0.320, 0.429] | 272 | 76 |
| dom | d75s1a | asu-rc/llama4-maverick-17b | 0.405 | [0.354, 0.458] | 341 | 80 |
| dom | d75s2a | asu-rc/llama4-maverick-17b | 0.413 | [0.359, 0.469] | 341 | 80 |
| dom | d75s3a | asu-rc/llama4-maverick-17b | 0.390 | [0.345, 0.432] | 341 | 80 |
| blk | d25s3 | asu-rc/mimo-v2-6-pro | 0.500 | [0.436, 0.565] | 220 | 74 |
| blk | d50s3 | asu-rc/mimo-v2-6-pro | 0.438 | [0.375, 0.504] | 272 | 76 |
| blk | d75s1a | asu-rc/mimo-v2-6-pro | 0.399 | [0.351, 0.450] | 341 | 80 |
| blk | d75s2a | asu-rc/mimo-v2-6-pro | 0.416 | [0.367, 0.463] | 341 | 80 |
| blk | d75s3a | asu-rc/mimo-v2-6-pro | 0.460 | [0.409, 0.511] | 341 | 80 |
| dom | d25s3 | asu-rc/mimo-v2-6-pro | 0.491 | [0.425, 0.556] | 220 | 74 |
| dom | d50s3 | asu-rc/mimo-v2-6-pro | 0.419 | [0.356, 0.477] | 272 | 76 |
| dom | d75s1a | asu-rc/mimo-v2-6-pro | 0.434 | [0.384, 0.484] | 341 | 80 |
| dom | d75s2a | asu-rc/mimo-v2-6-pro | 0.428 | [0.373, 0.479] | 341 | 80 |
| dom | d75s3a | asu-rc/mimo-v2-6-pro | 0.455 | [0.398, 0.509] | 341 | 80 |
| blk | d25s3 | asu-rc/minimax-m3 | 0.523 | [0.465, 0.583] | 220 | 74 |
| blk | d50s3 | asu-rc/minimax-m3 | 0.485 | [0.431, 0.540] | 272 | 76 |
| blk | d75s1a | asu-rc/minimax-m3 | 0.484 | [0.434, 0.532] | 341 | 80 |
| blk | d75s2a | asu-rc/minimax-m3 | 0.537 | [0.483, 0.588] | 341 | 80 |
| blk | d75s3a | asu-rc/minimax-m3 | 0.499 | [0.443, 0.555] | 341 | 80 |
| dom | d25s3 | asu-rc/minimax-m3 | 0.445 | [0.390, 0.500] | 220 | 74 |
| dom | d50s3 | asu-rc/minimax-m3 | 0.460 | [0.404, 0.513] | 272 | 76 |
| dom | d75s1a | asu-rc/minimax-m3 | 0.455 | [0.408, 0.500] | 341 | 80 |
| dom | d75s2a | asu-rc/minimax-m3 | 0.484 | [0.433, 0.537] | 341 | 80 |
| dom | d75s3a | asu-rc/minimax-m3 | 0.428 | [0.374, 0.488] | 341 | 80 |
| blk | d25s3 | asu-rc/mistral-large-4 | 0.509 | [0.453, 0.562] | 220 | 74 |
| blk | d50s3 | asu-rc/mistral-large-4 | 0.496 | [0.429, 0.560] | 272 | 76 |
| blk | d75s1a | asu-rc/mistral-large-4 | 0.475 | [0.423, 0.527] | 341 | 80 |
| blk | d75s2a | asu-rc/mistral-large-4 | 0.481 | [0.434, 0.527] | 341 | 80 |
| blk | d75s3a | asu-rc/mistral-large-4 | 0.481 | [0.419, 0.538] | 341 | 80 |
| dom | d25s3 | asu-rc/mistral-large-4 | 0.477 | [0.410, 0.543] | 220 | 74 |
| dom | d50s3 | asu-rc/mistral-large-4 | 0.511 | [0.447, 0.570] | 272 | 76 |
| dom | d75s1a | asu-rc/mistral-large-4 | 0.463 | [0.396, 0.526] | 341 | 80 |
| dom | d75s2a | asu-rc/mistral-large-4 | 0.449 | [0.395, 0.505] | 341 | 80 |
| dom | d75s3a | asu-rc/mistral-large-4 | 0.499 | [0.431, 0.563] | 341 | 80 |
| blk | d25s3 | asu-rc/muse-spark-open | 0.505 | [0.440, 0.569] | 220 | 74 |
| blk | d50s3 | asu-rc/muse-spark-open | 0.493 | [0.433, 0.549] | 272 | 76 |
| blk | d75s1a | asu-rc/muse-spark-open | 0.446 | [0.396, 0.497] | 341 | 80 |
| blk | d75s2a | asu-rc/muse-spark-open | 0.446 | [0.388, 0.500] | 341 | 80 |
| blk | d75s3a | asu-rc/muse-spark-open | 0.478 | [0.425, 0.533] | 341 | 80 |
| dom | d25s3 | asu-rc/muse-spark-open | 0.482 | [0.416, 0.548] | 220 | 74 |
| dom | d50s3 | asu-rc/muse-spark-open | 0.474 | [0.420, 0.530] | 272 | 76 |
| dom | d75s1a | asu-rc/muse-spark-open | 0.434 | [0.391, 0.477] | 341 | 80 |
| dom | d75s2a | asu-rc/muse-spark-open | 0.466 | [0.414, 0.518] | 341 | 80 |
| dom | d75s3a | asu-rc/muse-spark-open | 0.478 | [0.425, 0.532] | 341 | 80 |

**Rule effect** — `M_seq(rule) − M_seq(control)` (`rule_effect.csv`)

| family | lexicon | model | control | mean | ci | ci_excludes_zero | helped |
|---|---|---|---|---|---|---|---|
| blk | d25s3 | asu-rc/beam-1-0 | norule | 0.280 | [0.053, 0.533] | True | 0.591 |
| blk | d25s3 | asu-rc/beam-1-0 | norule_lenmatched | 0.307 | [0.075, 0.572] | True | 0.582 |
| blk | d50s3 | asu-rc/beam-1-0 | norule | 0.380 | [0.164, 0.607] | True | 0.566 |
| blk | d50s3 | asu-rc/beam-1-0 | norule_lenmatched | 0.370 | [0.163, 0.592] | True | 0.562 |
| blk | d75s1a | asu-rc/beam-1-0 | norule | 0.297 | [0.036, 0.583] | True | 0.548 |
| blk | d75s1a | asu-rc/beam-1-0 | norule_lenmatched | 0.328 | [0.055, 0.621] | True | 0.537 |
| blk | d75s2a | asu-rc/beam-1-0 | norule | 0.501 | [0.275, 0.730] | True | 0.566 |
| blk | d75s2a | asu-rc/beam-1-0 | norule_lenmatched | 0.495 | [0.266, 0.723] | True | 0.575 |
| blk | d75s3a | asu-rc/beam-1-0 | norule | 0.343 | [0.093, 0.613] | True | 0.578 |
| blk | d75s3a | asu-rc/beam-1-0 | norule_lenmatched | 0.333 | [0.081, 0.599] | True | 0.548 |
| dom | d25s3 | asu-rc/beam-1-0 | norule | 0.230 | [0.015, 0.466] | True | 0.545 |
| dom | d25s3 | asu-rc/beam-1-0 | norule_lenmatched | 0.254 | [0.032, 0.501] | True | 0.559 |
| dom | d50s3 | asu-rc/beam-1-0 | norule | 0.382 | [0.194, 0.595] | True | 0.577 |
| dom | d50s3 | asu-rc/beam-1-0 | norule_lenmatched | 0.415 | [0.223, 0.635] | True | 0.574 |
| dom | d75s1a | asu-rc/beam-1-0 | norule | 0.402 | [0.190, 0.632] | True | 0.569 |
| dom | d75s1a | asu-rc/beam-1-0 | norule_lenmatched | 0.412 | [0.204, 0.637] | True | 0.581 |
| dom | d75s2a | asu-rc/beam-1-0 | norule | 0.445 | [0.229, 0.675] | True | 0.569 |
| dom | d75s2a | asu-rc/beam-1-0 | norule_lenmatched | 0.472 | [0.262, 0.700] | True | 0.543 |
| dom | d75s3a | asu-rc/beam-1-0 | norule | 0.441 | [0.243, 0.656] | True | 0.604 |
| dom | d75s3a | asu-rc/beam-1-0 | norule_lenmatched | 0.422 | [0.224, 0.631] | True | 0.578 |
| blk | d25s3 | asu-rc/devstral2-123b | norule | 0.404 | [0.217, 0.608] | True | 0.614 |
| blk | d25s3 | asu-rc/devstral2-123b | norule_lenmatched | 0.413 | [0.226, 0.618] | True | 0.600 |
| blk | d50s3 | asu-rc/devstral2-123b | norule | 0.282 | [0.112, 0.464] | True | 0.559 |
| blk | d50s3 | asu-rc/devstral2-123b | norule_lenmatched | 0.261 | [0.092, 0.437] | True | 0.562 |
| blk | d75s1a | asu-rc/devstral2-123b | norule | 0.226 | [-0.062, 0.529] | False | 0.560 |
| blk | d75s1a | asu-rc/devstral2-123b | norule_lenmatched | 0.201 | [-0.085, 0.497] | False | 0.551 |
| blk | d75s2a | asu-rc/devstral2-123b | norule | 0.539 | [0.281, 0.792] | True | 0.581 |
| blk | d75s2a | asu-rc/devstral2-123b | norule_lenmatched | 0.536 | [0.268, 0.786] | True | 0.578 |
| blk | d75s3a | asu-rc/devstral2-123b | norule | 0.298 | [0.002, 0.589] | True | 0.543 |
| blk | d75s3a | asu-rc/devstral2-123b | norule_lenmatched | 0.290 | [-0.005, 0.585] | False | 0.545 |
| dom | d25s3 | asu-rc/devstral2-123b | norule | 0.278 | [0.094, 0.476] | True | 0.586 |
| dom | d25s3 | asu-rc/devstral2-123b | norule_lenmatched | 0.276 | [0.090, 0.472] | True | 0.568 |
| dom | d50s3 | asu-rc/devstral2-123b | norule | 0.218 | [0.062, 0.373] | True | 0.551 |
| dom | d50s3 | asu-rc/devstral2-123b | norule_lenmatched | 0.192 | [0.039, 0.350] | True | 0.529 |
| dom | d75s1a | asu-rc/devstral2-123b | norule | 0.132 | [-0.095, 0.373] | False | 0.554 |
| dom | d75s1a | asu-rc/devstral2-123b | norule_lenmatched | 0.115 | [-0.109, 0.345] | False | 0.557 |
| dom | d75s2a | asu-rc/devstral2-123b | norule | 0.505 | [0.261, 0.747] | True | 0.566 |
| dom | d75s2a | asu-rc/devstral2-123b | norule_lenmatched | 0.469 | [0.231, 0.709] | True | 0.572 |
| dom | d75s3a | asu-rc/devstral2-123b | norule | 0.210 | [-0.008, 0.437] | False | 0.525 |
| dom | d75s3a | asu-rc/devstral2-123b | norule_lenmatched | 0.179 | [-0.039, 0.398] | False | 0.507 |
| blk | d25s3 | asu-rc/gpt-oss-120b | norule | 0.303 | [0.018, 0.618] | True | 0.577 |
| blk | d25s3 | asu-rc/gpt-oss-120b | norule_lenmatched | 0.262 | [0.020, 0.521] | True | 0.545 |
| blk | d50s3 | asu-rc/gpt-oss-120b | norule | 0.397 | [0.141, 0.664] | True | 0.588 |
| blk | d50s3 | asu-rc/gpt-oss-120b | norule_lenmatched | 0.338 | [0.114, 0.560] | True | 0.533 |
| blk | d75s1a | asu-rc/gpt-oss-120b | norule | 0.091 | [-0.239, 0.414] | False | 0.540 |
| blk | d75s1a | asu-rc/gpt-oss-120b | norule_lenmatched | 0.034 | [-0.279, 0.319] | False | 0.522 |
| blk | d75s2a | asu-rc/gpt-oss-120b | norule | 0.247 | [0.004, 0.485] | True | 0.560 |
| blk | d75s2a | asu-rc/gpt-oss-120b | norule_lenmatched | 0.152 | [-0.059, 0.360] | False | 0.557 |
| blk | d75s3a | asu-rc/gpt-oss-120b | norule | -0.058 | [-0.352, 0.240] | False | 0.516 |
| blk | d75s3a | asu-rc/gpt-oss-120b | norule_lenmatched | -0.083 | [-0.394, 0.222] | False | 0.507 |
| dom | d25s3 | asu-rc/gpt-oss-120b | norule | 0.053 | [-0.223, 0.367] | False | 0.545 |
| dom | d25s3 | asu-rc/gpt-oss-120b | norule_lenmatched | 0.123 | [-0.106, 0.383] | False | 0.550 |
| dom | d50s3 | asu-rc/gpt-oss-120b | norule | 0.098 | [-0.148, 0.379] | False | 0.537 |
| dom | d50s3 | asu-rc/gpt-oss-120b | norule_lenmatched | 0.179 | [-0.035, 0.437] | False | 0.555 |
| dom | d75s1a | asu-rc/gpt-oss-120b | norule | 0.214 | [-0.009, 0.434] | False | 0.563 |
| dom | d75s1a | asu-rc/gpt-oss-120b | norule_lenmatched | 0.229 | [0.015, 0.437] | True | 0.554 |
| dom | d75s2a | asu-rc/gpt-oss-120b | norule | 0.266 | [0.027, 0.502] | True | 0.563 |
| dom | d75s2a | asu-rc/gpt-oss-120b | norule_lenmatched | 0.239 | [0.006, 0.457] | True | 0.543 |
| dom | d75s3a | asu-rc/gpt-oss-120b | norule | 0.207 | [-0.062, 0.454] | False | 0.569 |
| dom | d75s3a | asu-rc/gpt-oss-120b | norule_lenmatched | 0.143 | [-0.111, 0.380] | False | 0.572 |
| blk | d25s3 | asu-rc/hy4 | norule | 0.504 | [0.156, 0.904] | True | 0.618 |
| blk | d25s3 | asu-rc/hy4 | norule_lenmatched | 0.449 | [0.080, 0.840] | True | 0.591 |
| blk | d50s3 | asu-rc/hy4 | norule | 0.597 | [0.198, 1.035] | True | 0.570 |
| blk | d50s3 | asu-rc/hy4 | norule_lenmatched | 0.595 | [0.189, 1.049] | True | 0.533 |
| blk | d75s1a | asu-rc/hy4 | norule | 0.383 | [-0.075, 0.857] | False | 0.575 |
| blk | d75s1a | asu-rc/hy4 | norule_lenmatched | 0.357 | [-0.112, 0.847] | False | 0.560 |
| blk | d75s2a | asu-rc/hy4 | norule | 1.059 | [0.579, 1.566] | True | 0.613 |
| blk | d75s2a | asu-rc/hy4 | norule_lenmatched | 0.994 | [0.515, 1.498] | True | 0.575 |
| blk | d75s3a | asu-rc/hy4 | norule | 0.979 | [0.672, 1.308] | True | 0.589 |
| blk | d75s3a | asu-rc/hy4 | norule_lenmatched | 0.877 | [0.575, 1.204] | True | 0.595 |
| dom | d25s3 | asu-rc/hy4 | norule | 0.935 | [0.564, 1.339] | True | 0.682 |
| dom | d25s3 | asu-rc/hy4 | norule_lenmatched | 0.936 | [0.550, 1.381] | True | 0.645 |
| dom | d50s3 | asu-rc/hy4 | norule | 0.854 | [0.484, 1.262] | True | 0.603 |
| dom | d50s3 | asu-rc/hy4 | norule_lenmatched | 0.800 | [0.444, 1.199] | True | 0.574 |
| dom | d75s1a | asu-rc/hy4 | norule | 0.390 | [-0.022, 0.794] | False | 0.563 |
| dom | d75s1a | asu-rc/hy4 | norule_lenmatched | 0.344 | [-0.069, 0.752] | False | 0.566 |
| dom | d75s2a | asu-rc/hy4 | norule | 0.993 | [0.515, 1.504] | True | 0.575 |
| dom | d75s2a | asu-rc/hy4 | norule_lenmatched | 0.979 | [0.481, 1.495] | True | 0.560 |
| dom | d75s3a | asu-rc/hy4 | norule | 0.868 | [0.575, 1.164] | True | 0.589 |
| dom | d75s3a | asu-rc/hy4 | norule_lenmatched | 0.815 | [0.534, 1.101] | True | 0.578 |
| blk | d25s3 | asu-rc/inkling-small | norule | 0.991 | [0.590, 1.430] | True | 0.668 |
| blk | d25s3 | asu-rc/inkling-small | norule_lenmatched | 1.020 | [0.606, 1.467] | True | 0.605 |
| blk | d50s3 | asu-rc/inkling-small | norule | 1.045 | [0.687, 1.419] | True | 0.654 |
| blk | d50s3 | asu-rc/inkling-small | norule_lenmatched | 1.114 | [0.756, 1.484] | True | 0.625 |
| blk | d75s1a | asu-rc/inkling-small | norule | 0.681 | [0.362, 1.016] | True | 0.628 |
| blk | d75s1a | asu-rc/inkling-small | norule_lenmatched | 0.703 | [0.335, 1.066] | True | 0.622 |
| blk | d75s2a | asu-rc/inkling-small | norule | 0.860 | [0.479, 1.243] | True | 0.613 |
| blk | d75s2a | asu-rc/inkling-small | norule_lenmatched | 0.938 | [0.535, 1.345] | True | 0.622 |
| blk | d75s3a | asu-rc/inkling-small | norule | 1.178 | [0.877, 1.508] | True | 0.648 |
| blk | d75s3a | asu-rc/inkling-small | norule_lenmatched | 1.289 | [0.997, 1.615] | True | 0.669 |
| dom | d25s3 | asu-rc/inkling-small | norule | 0.881 | [0.540, 1.242] | True | 0.668 |
| dom | d25s3 | asu-rc/inkling-small | norule_lenmatched | 0.875 | [0.530, 1.226] | True | 0.664 |
| dom | d50s3 | asu-rc/inkling-small | norule | 1.026 | [0.699, 1.355] | True | 0.662 |
| dom | d50s3 | asu-rc/inkling-small | norule_lenmatched | 1.047 | [0.712, 1.399] | True | 0.629 |
| dom | d75s1a | asu-rc/inkling-small | norule | 0.779 | [0.460, 1.097] | True | 0.639 |
| dom | d75s1a | asu-rc/inkling-small | norule_lenmatched | 0.820 | [0.482, 1.151] | True | 0.642 |
| dom | d75s2a | asu-rc/inkling-small | norule | 0.909 | [0.537, 1.291] | True | 0.645 |
| dom | d75s2a | asu-rc/inkling-small | norule_lenmatched | 0.991 | [0.613, 1.388] | True | 0.645 |
| dom | d75s3a | asu-rc/inkling-small | norule | 1.225 | [0.963, 1.485] | True | 0.677 |
| dom | d75s3a | asu-rc/inkling-small | norule_lenmatched | 1.243 | [0.962, 1.528] | True | 0.666 |
| blk | d25s3 | asu-rc/llama4-maverick-17b | norule | 0.905 | [0.389, 1.482] | True | 0.645 |
| blk | d25s3 | asu-rc/llama4-maverick-17b | norule_lenmatched | 1.055 | [0.540, 1.613] | True | 0.673 |
| blk | d50s3 | asu-rc/llama4-maverick-17b | norule | 0.871 | [0.415, 1.353] | True | 0.599 |
| blk | d50s3 | asu-rc/llama4-maverick-17b | norule_lenmatched | 0.921 | [0.433, 1.457] | True | 0.599 |
| blk | d75s1a | asu-rc/llama4-maverick-17b | norule | 1.086 | [0.633, 1.598] | True | 0.598 |
| blk | d75s1a | asu-rc/llama4-maverick-17b | norule_lenmatched | 1.106 | [0.643, 1.630] | True | 0.595 |
| blk | d75s2a | asu-rc/llama4-maverick-17b | norule | 1.136 | [0.647, 1.665] | True | 0.610 |
| blk | d75s2a | asu-rc/llama4-maverick-17b | norule_lenmatched | 1.256 | [0.782, 1.791] | True | 0.601 |
| blk | d75s3a | asu-rc/llama4-maverick-17b | norule | 1.073 | [0.689, 1.473] | True | 0.610 |
| blk | d75s3a | asu-rc/llama4-maverick-17b | norule_lenmatched | 1.197 | [0.792, 1.613] | True | 0.619 |
| dom | d25s3 | asu-rc/llama4-maverick-17b | norule | 0.663 | [0.269, 1.114] | True | 0.550 |
| dom | d25s3 | asu-rc/llama4-maverick-17b | norule_lenmatched | 0.698 | [0.292, 1.141] | True | 0.573 |
| dom | d50s3 | asu-rc/llama4-maverick-17b | norule | 0.748 | [0.419, 1.126] | True | 0.555 |
| dom | d50s3 | asu-rc/llama4-maverick-17b | norule_lenmatched | 0.796 | [0.453, 1.188] | True | 0.548 |
| dom | d75s1a | asu-rc/llama4-maverick-17b | norule | 0.899 | [0.454, 1.357] | True | 0.589 |
| dom | d75s1a | asu-rc/llama4-maverick-17b | norule_lenmatched | 0.916 | [0.487, 1.364] | True | 0.587 |
| dom | d75s2a | asu-rc/llama4-maverick-17b | norule | 0.951 | [0.533, 1.371] | True | 0.581 |
| dom | d75s2a | asu-rc/llama4-maverick-17b | norule_lenmatched | 1.107 | [0.684, 1.520] | True | 0.560 |
| dom | d75s3a | asu-rc/llama4-maverick-17b | norule | 1.146 | [0.811, 1.490] | True | 0.584 |
| dom | d75s3a | asu-rc/llama4-maverick-17b | norule_lenmatched | 1.260 | [0.910, 1.614] | True | 0.604 |
| blk | d25s3 | asu-rc/mimo-v2-6-pro | norule | 0.378 | [0.093, 0.673] | True | 0.609 |
| blk | d25s3 | asu-rc/mimo-v2-6-pro | norule_lenmatched | 0.339 | [0.074, 0.620] | True | 0.614 |
| blk | d50s3 | asu-rc/mimo-v2-6-pro | norule | 0.522 | [0.270, 0.785] | True | 0.621 |
| blk | d50s3 | asu-rc/mimo-v2-6-pro | norule_lenmatched | 0.467 | [0.220, 0.722] | True | 0.592 |
| blk | d75s1a | asu-rc/mimo-v2-6-pro | norule | 0.459 | [0.240, 0.676] | True | 0.569 |
| blk | d75s1a | asu-rc/mimo-v2-6-pro | norule_lenmatched | 0.370 | [0.154, 0.588] | True | 0.563 |
| blk | d75s2a | asu-rc/mimo-v2-6-pro | norule | 0.666 | [0.404, 0.947] | True | 0.604 |
| blk | d75s2a | asu-rc/mimo-v2-6-pro | norule_lenmatched | 0.690 | [0.453, 0.953] | True | 0.616 |
| blk | d75s3a | asu-rc/mimo-v2-6-pro | norule | 0.444 | [0.255, 0.644] | True | 0.601 |
| blk | d75s3a | asu-rc/mimo-v2-6-pro | norule_lenmatched | 0.364 | [0.185, 0.553] | True | 0.581 |
| dom | d25s3 | asu-rc/mimo-v2-6-pro | norule | 0.332 | [0.054, 0.627] | True | 0.555 |
| dom | d25s3 | asu-rc/mimo-v2-6-pro | norule_lenmatched | 0.339 | [0.076, 0.622] | True | 0.568 |
| dom | d50s3 | asu-rc/mimo-v2-6-pro | norule | 0.519 | [0.261, 0.799] | True | 0.577 |
| dom | d50s3 | asu-rc/mimo-v2-6-pro | norule_lenmatched | 0.514 | [0.265, 0.781] | True | 0.551 |
| dom | d75s1a | asu-rc/mimo-v2-6-pro | norule | 0.440 | [0.247, 0.650] | True | 0.560 |
| dom | d75s1a | asu-rc/mimo-v2-6-pro | norule_lenmatched | 0.403 | [0.213, 0.598] | True | 0.569 |
| dom | d75s2a | asu-rc/mimo-v2-6-pro | norule | 0.592 | [0.349, 0.846] | True | 0.581 |
| dom | d75s2a | asu-rc/mimo-v2-6-pro | norule_lenmatched | 0.635 | [0.407, 0.874] | True | 0.598 |
| dom | d75s3a | asu-rc/mimo-v2-6-pro | norule | 0.469 | [0.277, 0.663] | True | 0.540 |
| dom | d75s3a | asu-rc/mimo-v2-6-pro | norule_lenmatched | 0.452 | [0.252, 0.651] | True | 0.519 |
| blk | d25s3 | asu-rc/minimax-m3 | norule | 0.248 | [-0.144, 0.683] | False | 0.586 |
| blk | d25s3 | asu-rc/minimax-m3 | norule_lenmatched | 0.270 | [-0.142, 0.719] | False | 0.586 |
| blk | d50s3 | asu-rc/minimax-m3 | norule | 0.458 | [0.111, 0.853] | True | 0.588 |
| blk | d50s3 | asu-rc/minimax-m3 | norule_lenmatched | 0.479 | [0.117, 0.877] | True | 0.610 |
| blk | d75s1a | asu-rc/minimax-m3 | norule | 0.390 | [0.071, 0.740] | True | 0.578 |
| blk | d75s1a | asu-rc/minimax-m3 | norule_lenmatched | 0.421 | [0.123, 0.757] | True | 0.569 |
| blk | d75s2a | asu-rc/minimax-m3 | norule | 0.856 | [0.546, 1.195] | True | 0.595 |
| blk | d75s2a | asu-rc/minimax-m3 | norule_lenmatched | 0.849 | [0.559, 1.146] | True | 0.587 |
| blk | d75s3a | asu-rc/minimax-m3 | norule | 0.397 | [0.130, 0.675] | True | 0.531 |
| blk | d75s3a | asu-rc/minimax-m3 | norule_lenmatched | 0.399 | [0.137, 0.663] | True | 0.545 |
| dom | d25s3 | asu-rc/minimax-m3 | norule | 0.496 | [0.161, 0.858] | True | 0.564 |
| dom | d25s3 | asu-rc/minimax-m3 | norule_lenmatched | 0.382 | [0.017, 0.771] | True | 0.527 |
| dom | d50s3 | asu-rc/minimax-m3 | norule | 0.584 | [0.238, 0.954] | True | 0.551 |
| dom | d50s3 | asu-rc/minimax-m3 | norule_lenmatched | 0.508 | [0.162, 0.888] | True | 0.562 |
| dom | d75s1a | asu-rc/minimax-m3 | norule | 0.388 | [0.096, 0.700] | True | 0.557 |
| dom | d75s1a | asu-rc/minimax-m3 | norule_lenmatched | 0.418 | [0.136, 0.730] | True | 0.584 |
| dom | d75s2a | asu-rc/minimax-m3 | norule | 0.613 | [0.293, 0.948] | True | 0.548 |
| dom | d75s2a | asu-rc/minimax-m3 | norule_lenmatched | 0.624 | [0.296, 0.961] | True | 0.534 |
| dom | d75s3a | asu-rc/minimax-m3 | norule | 0.395 | [0.141, 0.645] | True | 0.575 |
| dom | d75s3a | asu-rc/minimax-m3 | norule_lenmatched | 0.413 | [0.158, 0.665] | True | 0.572 |
| blk | d25s3 | asu-rc/mistral-large-4 | norule | 0.969 | [-0.380, 2.332] | False | 0.645 |
| blk | d25s3 | asu-rc/mistral-large-4 | norule_lenmatched | 0.657 | [-0.597, 1.920] | False | 0.641 |
| blk | d50s3 | asu-rc/mistral-large-4 | norule | 1.474 | [0.581, 2.432] | True | 0.640 |
| blk | d50s3 | asu-rc/mistral-large-4 | norule_lenmatched | 1.344 | [0.367, 2.272] | True | 0.621 |
| blk | d75s1a | asu-rc/mistral-large-4 | norule | 0.273 | [-0.787, 1.376] | False | 0.589 |
| blk | d75s1a | asu-rc/mistral-large-4 | norule_lenmatched | 0.792 | [-0.111, 1.763] | False | 0.595 |
| blk | d75s2a | asu-rc/mistral-large-4 | norule | 0.911 | [0.064, 1.865] | True | 0.610 |
| blk | d75s2a | asu-rc/mistral-large-4 | norule_lenmatched | 0.719 | [-0.098, 1.531] | False | 0.619 |
| blk | d75s3a | asu-rc/mistral-large-4 | norule | 0.814 | [-0.080, 1.656] | False | 0.613 |
| blk | d75s3a | asu-rc/mistral-large-4 | norule_lenmatched | 0.661 | [-0.309, 1.610] | False | 0.604 |
| dom | d25s3 | asu-rc/mistral-large-4 | norule | 0.377 | [-0.577, 1.369] | False | 0.641 |
| dom | d25s3 | asu-rc/mistral-large-4 | norule_lenmatched | 0.534 | [-0.556, 1.643] | False | 0.614 |
| dom | d50s3 | asu-rc/mistral-large-4 | norule | 0.186 | [-0.767, 1.134] | False | 0.574 |
| dom | d50s3 | asu-rc/mistral-large-4 | norule_lenmatched | 0.320 | [-0.633, 1.342] | False | 0.577 |
| dom | d75s1a | asu-rc/mistral-large-4 | norule | 0.266 | [-0.706, 1.336] | False | 0.595 |
| dom | d75s1a | asu-rc/mistral-large-4 | norule_lenmatched | 0.091 | [-1.002, 1.262] | False | 0.563 |
| dom | d75s2a | asu-rc/mistral-large-4 | norule | 1.200 | [0.229, 2.148] | True | 0.628 |
| dom | d75s2a | asu-rc/mistral-large-4 | norule_lenmatched | 0.892 | [-0.144, 1.925] | False | 0.613 |
| dom | d75s3a | asu-rc/mistral-large-4 | norule | 0.226 | [-0.932, 1.391] | False | 0.592 |
| dom | d75s3a | asu-rc/mistral-large-4 | norule_lenmatched | 0.772 | [-0.339, 1.952] | False | 0.584 |
| blk | d25s3 | asu-rc/muse-spark-open | norule | 0.291 | [0.129, 0.465] | True | 0.645 |
| blk | d25s3 | asu-rc/muse-spark-open | norule_lenmatched | 0.263 | [0.105, 0.432] | True | 0.636 |
| blk | d50s3 | asu-rc/muse-spark-open | norule | 0.213 | [0.050, 0.374] | True | 0.574 |
| blk | d50s3 | asu-rc/muse-spark-open | norule_lenmatched | 0.211 | [0.054, 0.370] | True | 0.562 |
| blk | d75s1a | asu-rc/muse-spark-open | norule | 0.239 | [0.038, 0.463] | True | 0.560 |
| blk | d75s1a | asu-rc/muse-spark-open | norule_lenmatched | 0.259 | [0.066, 0.474] | True | 0.566 |
| blk | d75s2a | asu-rc/muse-spark-open | norule | 0.488 | [0.272, 0.709] | True | 0.639 |
| blk | d75s2a | asu-rc/muse-spark-open | norule_lenmatched | 0.505 | [0.277, 0.730] | True | 0.636 |
| blk | d75s3a | asu-rc/muse-spark-open | norule | 0.301 | [0.105, 0.497] | True | 0.607 |
| blk | d75s3a | asu-rc/muse-spark-open | norule_lenmatched | 0.303 | [0.103, 0.510] | True | 0.592 |
| dom | d25s3 | asu-rc/muse-spark-open | norule | 0.168 | [-0.002, 0.347] | False | 0.618 |
| dom | d25s3 | asu-rc/muse-spark-open | norule_lenmatched | 0.077 | [-0.079, 0.247] | False | 0.573 |
| dom | d50s3 | asu-rc/muse-spark-open | norule | 0.136 | [-0.013, 0.309] | False | 0.544 |
| dom | d50s3 | asu-rc/muse-spark-open | norule_lenmatched | 0.110 | [-0.043, 0.276] | False | 0.515 |
| dom | d75s1a | asu-rc/muse-spark-open | norule | 0.157 | [-0.031, 0.379] | False | 0.563 |
| dom | d75s1a | asu-rc/muse-spark-open | norule_lenmatched | 0.170 | [-0.011, 0.372] | False | 0.557 |
| dom | d75s2a | asu-rc/muse-spark-open | norule | 0.381 | [0.174, 0.599] | True | 0.607 |
| dom | d75s2a | asu-rc/muse-spark-open | norule_lenmatched | 0.334 | [0.135, 0.540] | True | 0.598 |
| dom | d75s3a | asu-rc/muse-spark-open | norule | 0.326 | [0.137, 0.517] | True | 0.584 |
| dom | d75s3a | asu-rc/muse-spark-open | norule_lenmatched | 0.282 | [0.100, 0.469] | True | 0.569 |

**Extinction** — Kaplan–Meier median shots (`kstar_survival.csv`)

| family | model | population | median | ci | n | cens |
|---|---|---|---|---|---|---|
| blk | asu-rc/beam-1-0 | ALL_SITES | 0 | [0.000, 0.812] | 205 | 0.049 |
| blk | asu-rc/beam-1-0 | INITIALLY_WRONG | 3.44573 | [2.146, 8.555] | 102 | 0.098 |
| dom | asu-rc/beam-1-0 | ALL_SITES | 0.366671 | [0.000, 1.190] | 195 | 0.056 |
| dom | asu-rc/beam-1-0 | INITIALLY_WRONG | 2.66458 | [1.795, 3.725] | 101 | 0.109 |
| blk | asu-rc/devstral2-123b | ALL_SITES | 0 | [0.000, 0.316] | 205 | 0.083 |
| blk | asu-rc/devstral2-123b | INITIALLY_WRONG | 8.4 | [3.134, 12.509] | 95 | 0.179 |
| dom | asu-rc/devstral2-123b | ALL_SITES | 0 | [0.000, 0.907] | 195 | 0.087 |
| dom | asu-rc/devstral2-123b | INITIALLY_WRONG | 5.68421 | [2.333, 10.667] | 88 | 0.193 |
| blk | asu-rc/gpt-oss-120b | ALL_SITES | 0.87089 | [0.000, 12.848] | 205 | 0.341 |
| blk | asu-rc/gpt-oss-120b | INITIALLY_WRONG | NOT REACHED | [—, —] | 105 | 0.667 |
| dom | asu-rc/gpt-oss-120b | ALL_SITES | 0.142857 | [0.000, 6.667] | 195 | 0.282 |
| dom | asu-rc/gpt-oss-120b | INITIALLY_WRONG | NOT REACHED | [—, —] | 99 | 0.556 |
| blk | asu-rc/hy4 | ALL_SITES | 0 | [0.000, 0.000] | 205 | 0.054 |
| blk | asu-rc/hy4 | INITIALLY_WRONG | 3.64175 | [1.969, 5.685] | 84 | 0.131 |
| dom | asu-rc/hy4 | ALL_SITES | 0 | [0.000, 0.000] | 195 | 0.051 |
| dom | asu-rc/hy4 | INITIALLY_WRONG | 1.09778 | [0.902, 1.993] | 73 | 0.137 |
| blk | asu-rc/inkling-small | ALL_SITES | 0 | [0.000, 0.561] | 205 | 0.132 |
| blk | asu-rc/inkling-small | INITIALLY_WRONG | 9.11628 | [6.000, 16.000] | 93 | 0.290 |
| dom | asu-rc/inkling-small | ALL_SITES | 0 | [0.000, 0.907] | 195 | 0.092 |
| dom | asu-rc/inkling-small | INITIALLY_WRONG | 2.90909 | [1.647, 8.000] | 92 | 0.196 |
| blk | asu-rc/llama4-maverick-17b | ALL_SITES | 0.15 | [0.000, 1.800] | 205 | 0.083 |
| blk | asu-rc/llama4-maverick-17b | INITIALLY_WRONG | 9.44144 | [5.600, 13.539] | 104 | 0.163 |
| dom | asu-rc/llama4-maverick-17b | ALL_SITES | 0 | [0.000, 0.000] | 195 | 0.067 |
| dom | asu-rc/llama4-maverick-17b | INITIALLY_WRONG | 8 | [3.143, 12.800] | 76 | 0.171 |
| blk | asu-rc/mimo-v2-6-pro | ALL_SITES | 0 | [0.000, 0.000] | 205 | 0.049 |
| blk | asu-rc/mimo-v2-6-pro | INITIALLY_WRONG | 6.70968 | [1.375, 9.326] | 80 | 0.125 |
| dom | asu-rc/mimo-v2-6-pro | ALL_SITES | 0 | [0.000, 0.000] | 195 | 0.046 |
| dom | asu-rc/mimo-v2-6-pro | INITIALLY_WRONG | 3.87498 | [1.795, 10.571] | 70 | 0.129 |
| blk | asu-rc/minimax-m3 | ALL_SITES | 0.185185 | [0.000, 1.000] | 205 | 0.063 |
| blk | asu-rc/minimax-m3 | INITIALLY_WRONG | 3.75011 | [1.998, 8.000] | 107 | 0.121 |
| dom | asu-rc/minimax-m3 | ALL_SITES | 0 | [0.000, 0.458] | 195 | 0.036 |
| dom | asu-rc/minimax-m3 | INITIALLY_WRONG | 1.77698 | [1.200, 3.601] | 90 | 0.078 |
| blk | asu-rc/mistral-large-4 | ALL_SITES | 0 | [0.000, 0.187] | 205 | 0.078 |
| blk | asu-rc/mistral-large-4 | INITIALLY_WRONG | 1.99272 | [1.064, 4.354] | 96 | 0.167 |
| dom | asu-rc/mistral-large-4 | ALL_SITES | 0 | [0.000, 0.046] | 195 | 0.036 |
| dom | asu-rc/mistral-large-4 | INITIALLY_WRONG | 1.67158 | [1.043, 2.580] | 81 | 0.086 |

## Artifacts

- **csv/** — 19 of 19 registered files present (tables)
- **plots/** — 24 of 24 registered files present (12 figures x PNG/SVG)
- **reports/** — 10 of 10 registered files present (Markdown reports)

Counted against the pipeline's registry (`p33/artifacts.py`) after every other artifact of this export was written; unregistered files are not counted.
