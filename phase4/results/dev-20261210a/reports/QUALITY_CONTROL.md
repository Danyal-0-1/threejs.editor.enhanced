# Quality control — `dev-20261210a`

> **Run** `dev-20261210a` · **stage** DEVELOPMENT · **status** PARTIAL
>
> **Confirmatory evidence is possible only in a held-out run after the development analysis is frozen. These results are not confirmatory.**

> ⚠️ **PARTIAL RUN** — some expected cells are missing, failed or corrupt. Every number below covers completed cells only.

## Arm A measurement health

| rows | ok | excluded | exact_zero_margins | ties | merged_share |
|---|---|---|---|---|---|
| 91028 | 91028 | 0 | 908 | 908 | 0.464 |

## Split and exclusion audit

| record_type | count |
|---|---|
| cell_class | 110 |
| dropped_site | 1670 |

## Failed cells

| experiment | cell_key | kind | error_type | message |
|---|---|---|---|---|
| primary | primary_blk_d25s3_ladder_0__3755639114de5648 | ERROR | APIError | asu-rc/muse-spark-open: position 1 has no log-probability for its own token |
| primary | primary_blk_d50s3_ladder_0__bdf3970277cb59ce | ERROR | APIError | asu-rc/muse-spark-open: position 1 has no log-probability for its own token |
| primary | primary_blk_d75s1a_ladder_0__f7a9e159e14cf7ae | ERROR | APIError | asu-rc/muse-spark-open: position 1 has no log-probability for its own token |
| primary | primary_blk_d75s2a_ladder_0__d3161a23151b7a23 | ERROR | APIError | asu-rc/muse-spark-open: position 1 has no log-probability for its own token |
| primary | primary_blk_d75s3a_ladder_0__b6f46cd083d47fe0 | ERROR | APIError | asu-rc/muse-spark-open: position 1 has no log-probability for its own token |
| primary | primary_dom_d25s3_ladder_0__be4feb89a58ec29a | ERROR | APIError | asu-rc/muse-spark-open: position 1 has no log-probability for its own token |
| primary | primary_dom_d50s3_ladder_0__545231281df86661 | ERROR | APIError | asu-rc/muse-spark-open: position 1 has no log-probability for its own token |
| primary | primary_dom_d75s1a_ladder_0__386134ecea2bf9d4 | ERROR | APIError | asu-rc/muse-spark-open: position 1 has no log-probability for its own token |
| primary | primary_dom_d75s2a_ladder_0__07f19391e1ed7aca | ERROR | APIError | asu-rc/muse-spark-open: position 1 has no log-probability for its own token |
| primary | primary_dom_d75s3a_ladder_0__5f320c779e28a3b9 | ERROR | APIError | asu-rc/muse-spark-open: position 1 has no log-probability for its own token |

## Demonstration leakage

Enforced, not merely checked: `score_primary_cell` raises if `demos.audit` finds any leak, so a completed ladder row is leak-free by construction.

## Extinction curve shape

| family | model | share_nonmonotone | share_recrossed_down | share_already_correct |
|---|---|---|---|---|
| blk | asu-rc/beam-1-0 | 0.990244 | 0.458537 | 0.502439 |
| dom | asu-rc/beam-1-0 | 0.964103 | 0.415385 | 0.482051 |
| blk | asu-rc/devstral2-123b | 0.97561 | 0.395122 | 0.536585 |
| dom | asu-rc/devstral2-123b | 0.984615 | 0.394872 | 0.548718 |
| blk | asu-rc/gpt-oss-120b | 0.990244 | 0.209756 | 0.487805 |
| dom | asu-rc/gpt-oss-120b | 1 | 0.215385 | 0.492308 |
| blk | asu-rc/hy4 | 0.995122 | 0.478049 | 0.590244 |
| dom | asu-rc/hy4 | 0.984615 | 0.528205 | 0.625641 |
| blk | asu-rc/inkling-small | 0.970732 | 0.326829 | 0.546341 |
| dom | asu-rc/inkling-small | 0.933333 | 0.430769 | 0.528205 |
| blk | asu-rc/llama4-maverick-17b | 0.970732 | 0.4 | 0.492683 |
| dom | asu-rc/llama4-maverick-17b | 0.979487 | 0.461538 | 0.610256 |
| blk | asu-rc/mimo-v2-6-pro | 0.985366 | 0.478049 | 0.609756 |
| dom | asu-rc/mimo-v2-6-pro | 0.974359 | 0.420513 | 0.641026 |
| blk | asu-rc/minimax-m3 | 0.985366 | 0.478049 | 0.478049 |
| dom | asu-rc/minimax-m3 | 0.969231 | 0.497436 | 0.538462 |
| blk | asu-rc/mistral-large-4 | 0.985366 | 0.517073 | 0.531707 |
| dom | asu-rc/mistral-large-4 | 0.979487 | 0.584615 | 0.584615 |
