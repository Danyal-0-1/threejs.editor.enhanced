# Kaplan-Meier medians, corrected (deviation D14): `heldout-20261007a`

Made by `phase4/scripts/km_median_d14.py` on 2026-12-10.

**The fault.** The median is the first event at which the survival curve S <= 1/2; computed in floating point, a curve that reaches exactly 1/2 could come out as 0.5000000000000001 and move the median to the next event. D14 computes S in exact fractions.

**How this was made.** For every group the script first reproduced the exported median and its interval with the old arithmetic and the run's own bootstrap (B = 2000, seed 20261002, clusters = template): all 84 medians and intervals reproduced exactly. Then it computed both again in exact arithmetic.

**Result.** 84 groups (model x grammar x population). The registered endpoint is the INITIALLY_WRONG population: there, **14 of 42 medians moved**; 7 intervals moved. Every other number of the run is unchanged.

| model | grammar | exported median | D14 median | exported 95% interval | D14 95% interval |
|---|---|---:|---:|---|---|
| Qwen/Qwen2.5-Coder-0.5B | blk | 4.97 | **4.36** | [1.85, 11.72] | [1.85, 11.60] |
| Qwen/Qwen2.5-Coder-0.5B | dom | 2.58 | **1.83** | [1.25, 6.46] | [1.25, 6.46] |
| Qwen/Qwen2.5-Coder-0.5B-Instruct | blk | 9.10 | **8.74** | [3.70, 12.14] | [3.50, 12.13] |
| Qwen/Qwen2.5-Coder-0.5B-Instruct | dom | 4.60 | **4.53** | [1.58, 12.75] | [1.58, 12.75] |
| Qwen/Qwen2.5-Coder-1.5B | blk | 5.19 | **4.78** | [2.67, 11.68] | [2.67, 11.68] |
| Qwen/Qwen2.5-Coder-14B-Instruct | blk | 6.28 | **5.95** | [1.96, 10.29] | [1.96, 10.29] |
| Qwen/Qwen2.5-Coder-3B-Instruct | blk | 7.14 | **6.18** | [3.11, 16.33] | [2.58, 16.33] |
| Qwen/Qwen2.5-Coder-7B | blk | 11.04 | **10.95** | [5.86, 18.64] | [5.45, 18.64] |
| Qwen/Qwen2.5-Coder-7B | dom | 2.67 | **2.67** | [1.59, 7.05] | [1.41, 7.05] |
| Qwen/Qwen2.5-Coder-7B-Instruct | blk | 10.53 | **10.53** | [5.35, 18.49] | [4.65, 18.49] |
| deepseek-ai/deepseek-coder-1.3b-base | dom | 3.27 | **3.06** | [1.87, 6.26] | [1.87, 6.26] |
| deepseek-ai/deepseek-coder-1.3b-instruct | dom | 3.62 | **3.58** | [1.77, 7.12] | [1.77, 7.12] |
| deepseek-ai/deepseek-coder-33b-base | dom | 1.94 | **1.94** | [1.46, 3.05] | [1.46, 3.00] |
| meta-llama/Llama-3.2-1B | blk | 6.86 | **5.30** | [2.17, 11.41] | [2.17, 11.41] |
| meta-llama/Llama-3.2-1B | dom | 1.49 | **1.47** | [0.96, 3.63] | [0.96, 3.63] |
| meta-llama/Llama-3.2-1B-Instruct | blk | 3.58 | **3.15** | [1.39, 13.29] | [1.39, 13.29] |
| meta-llama/Llama-3.2-1B-Instruct | dom | 1.57 | **1.54** | [0.87, 3.02] | [0.87, 3.02] |

Every group, both populations: `km_medians_d14.csv`.
