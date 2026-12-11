# Kaplan-Meier medians, corrected (deviation D14): `dev-20261023a`

Made by `phase4/scripts/km_median_d14.py` on 2026-12-10.

**The fault.** The median is the first event at which the survival curve S <= 1/2; computed in floating point, a curve that reaches exactly 1/2 could come out as 0.5000000000000001 and move the median to the next event. D14 computes S in exact fractions.

**How this was made.** For every group the script first reproduced the exported median and its interval with the old arithmetic and the run's own bootstrap (B = 2000, seed 20261002, clusters = template): all 36 medians and intervals reproduced exactly. Then it computed both again in exact arithmetic.

**Result.** 36 groups (model x grammar x population). The registered endpoint is the INITIALLY_WRONG population: there, **6 of 18 medians moved**; 4 intervals moved. Every other number of the run is unchanged.

| model | grammar | exported median | D14 median | exported 95% interval | D14 95% interval |
|---|---|---:|---:|---|---|
| asu-rc/deepseek-v4-1-flash | blk | 5.93 | **5.43** | [3.05, 12.22] | [3.05, 11.25] |
| asu-rc/gemma4-31b-it | blk | 2.70 | **2.58** | [1.66, 4.03] | [1.66, 4.03] |
| asu-rc/gemma4-31b-it | dom | 1.68 | **1.68** | [1.29, 3.36] | [1.29, 3.17] |
| asu-rc/olmo3-32b-think | dom | 5.39 | **5.39** | [2.83, 11.65] | [2.83, 11.56] |
| asu-rc/olmo3-7b-instruct | blk | 12.09 | **12.06** | [6.50, 17.71] | [6.50, 17.71] |
| asu-rc/olmo3-7b-instruct | dom | 9.44 | **7.27** | [3.33, 31.47] | [3.33, 31.47] |
| asu-rc/qwen3-coder-30b-a3b-instruct | blk | 5.91 | **5.06** | [3.00, 14.77] | [3.00, 14.77] |
| asu-rc/qwen35-122b-a10b | blk | 5.98 | **5.75** | [2.34, 7.80] | [2.34, 7.80] |
| asu-rc/qwen35-27b | blk | 1.89 | **1.89** | [1.40, 9.27] | [1.40, 9.06] |

Every group, both populations: `km_medians_d14.csv`.
