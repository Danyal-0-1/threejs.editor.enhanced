# Table 7. Pairs from one lab: the change in reversion (with the token table), second minus first

kind = size: a smaller and a larger model of one family (one post-training variant); kind = thinking: the instruct and the thinking model of the same weights. Change = reversion(second) − reversion(first), as a share of sites; 95% paired template-cluster bootstrap (the same resample for both models, stream `<grammar>/reversion/instruct`), B = 2000. Exploratory.

| kind | pair | first | second | first_B | second_B | dom_change | dom_ci95 | dom_excludes_zero | blk_change | blk_ci95 | blk_excludes_zero |
|---|---|---|---|---|---|---|---|---|---|---|---|
| size | Qwen2.5-Coder (ladder ends) | Qwen2.5-Coder 0.5B Instruct | Qwen2.5-Coder 32B Instruct | 0.5 | 32 | -0.0449 | [-0.1034, +0.0106] | False | 0.0132 | [-0.0492, +0.0744] | False |
| size | DeepSeek-Coder | DeepSeek-Coder 1.3B Instruct | DeepSeek-Coder 33B Instruct | 1.3 | 33 | 0.0251 | [-0.0157, +0.0662] | False | -0.0231 | [-0.0735, +0.0251] | False |
| size | OLMo 3 Instruct | OLMo 3 7B Instruct | OLMo 3 32B Instruct | 7 | 32 | -0.0020 | [-0.0498, +0.0480] | False | -0.0086 | [-0.0562, +0.0429] | False |
| size | Qwen3.5 | Qwen3.5 27B | Qwen3.5 397B-A17B | 27 | 397 | 0.0198 | [-0.0261, +0.0649] | False | 0.0132 | [-0.0413, +0.0619] | False |
| size | Qwen3 Instruct | Qwen3 30B-A3B Instruct | Qwen3 235B-A22B Instruct | 30 | 235 | -0.0370 | [-0.0834, +0.0015] | False | 0.0053 | [-0.0333, +0.0407] | False |
| size | Qwen3 Thinking | Qwen3 30B-A3B Thinking | Qwen3 235B-A22B Thinking | 30 | 235 | 0.0020 | [-0.0435, +0.0492] | False | -0.0033 | [-0.0447, +0.0369] | False |
| size | Inkling 2 | Inkling 2 Mini | Inkling 2 Small | 26 | 594 | -0.0785 | [-0.1184, -0.0377] | True | -0.0858 | [-0.1284, -0.0423] | True |
| size | Llama 4 | Llama 4 Scout | Llama 4 Maverick | 109 | 400 | -0.0561 | [-0.1159, +0.0060] | False | 0.0145 | [-0.0328, +0.0639] | False |
| size | Hy4 | Hy4-Flash | Hy4 | 220 | 770 | -0.0059 | [-0.0488, +0.0364] | False | 0.0185 | [-0.0310, +0.0649] | False |
| size | MiMo-V2.6 | MiMo-V2.6-Flash | MiMo-V2.6-Pro | 309 | 1000 | -0.0053 | [-0.0436, +0.0344] | False | -0.0317 | [-0.0667, +0.0055] | False |
| size | GLM (5.3-Flash vs 5.2) | GLM-5.3-Flash | GLM-5.2 | 320 | 740 | 0.0211 | [-0.0162, +0.0589] | False | 0.0040 | [-0.0277, +0.0360] | False |
| thinking | OLMo 3 32B | OLMo 3 32B Instruct | OLMo 3 32B Think | 32 | 32 | 0.0139 | [-0.0123, +0.0397] | False | 0.0310 | [-0.0047, +0.0671] | False |
| thinking | Qwen3 30B-A3B | Qwen3 30B-A3B Instruct | Qwen3 30B-A3B Thinking | 30 | 30 | 0.0125 | [-0.0306, +0.0518] | False | 0.0284 | [-0.0020, +0.0570] | False |
| thinking | Qwen3 235B-A22B | Qwen3 235B-A22B Instruct | Qwen3 235B-A22B Thinking | 235 | 235 | 0.0515 | [+0.0198, +0.0831] | True | 0.0198 | [-0.0170, +0.0546] | False |
