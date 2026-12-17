# Quality control — `dev-20261215a`

> **Run** `dev-20261215a` · **stage** DEVELOPMENT · **status** COMPLETE
>
> **Confirmatory evidence is possible only in a held-out run after the development analysis is frozen. These results are not confirmatory.**

## Arm A measurement health

| rows | ok | excluded | exact_zero_margins | ties | merged_share |
|---|---|---|---|---|---|
| 109080 | 109080 | 0 | 1510 | 1510 | 0.410 |

## Split and exclusion audit

| record_type | count |
|---|---|
| cell_class | 120 |
| dropped_site | 1670 |

## Failed cells

_none_

## Demonstration leakage

Enforced, not merely checked: `score_primary_cell` raises if `demos.audit` finds any leak, so a completed ladder row is leak-free by construction.

## Extinction curve shape

| family | model | share_nonmonotone | share_recrossed_down | share_already_correct |
|---|---|---|---|---|
| blk | asu-rc/glm-5-2 | 0.95122 | 0.443902 | 0.502439 |
| dom | asu-rc/glm-5-2 | 0.948718 | 0.425641 | 0.517949 |
| blk | asu-rc/glm-5-3-flash | 0.980488 | 0.502439 | 0.478049 |
| dom | asu-rc/glm-5-3-flash | 0.974359 | 0.492308 | 0.558974 |
| blk | asu-rc/hy4-flash | 0.990244 | 0.317073 | 0.590244 |
| dom | asu-rc/hy4-flash | 0.984615 | 0.338462 | 0.6 |
| blk | asu-rc/inkling2-mini | 0.985366 | 0.55122 | 0.580488 |
| dom | asu-rc/inkling2-mini | 0.948718 | 0.564103 | 0.502564 |
| blk | asu-rc/inkling2-small | 0.980488 | 0.482927 | 0.604878 |
| dom | asu-rc/inkling2-small | 0.974359 | 0.507692 | 0.620513 |
| blk | asu-rc/llama4-scout-17b | 0.990244 | 0.429268 | 0.531707 |
| dom | asu-rc/llama4-scout-17b | 1 | 0.410256 | 0.54359 |
| blk | asu-rc/mimo-v2-6-flash | 0.990244 | 0.463415 | 0.585366 |
| dom | asu-rc/mimo-v2-6-flash | 0.974359 | 0.502564 | 0.569231 |
| blk | asu-rc/qwen3-235b-a22b-instruct-2507 | 0.965854 | 0.473171 | 0.453659 |
| dom | asu-rc/qwen3-235b-a22b-instruct-2507 | 0.979487 | 0.471795 | 0.482051 |
| blk | asu-rc/qwen3-235b-a22b-thinking-2507 | 0.995122 | 0.370732 | 0.473171 |
| dom | asu-rc/qwen3-235b-a22b-thinking-2507 | 0.974359 | 0.502564 | 0.512821 |
| blk | asu-rc/qwen3-30b-a3b-instruct-2507 | 0.960976 | 0.360976 | 0.458537 |
| dom | asu-rc/qwen3-30b-a3b-instruct-2507 | 0.938462 | 0.369231 | 0.446154 |
| blk | asu-rc/qwen3-30b-a3b-thinking-2507 | 0.941463 | 0.326829 | 0.458537 |
| dom | asu-rc/qwen3-30b-a3b-thinking-2507 | 0.917949 | 0.384615 | 0.441026 |
| blk | asu-rc/qwen4-35b-a3b | 0.995122 | 0.4 | 0.512195 |
| dom | asu-rc/qwen4-35b-a3b | 0.964103 | 0.507692 | 0.579487 |
