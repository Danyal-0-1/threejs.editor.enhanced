# Table A1. Precision: ties and margins next to zero, all three Arm A conditions

share_on_1_32_grid: of a served model's margins between single tokens, the share that is a whole multiple of 1/32 nat. A margin is a difference of two log-probabilities from two requests: when the server rounds its scores and both requests are computed alike, it lands on the grid; batching with other requests moves it off (Table A2). By chance alone the share would be about 0.

| phase | model | arm_a_margins | ties | tie_share | within_1_8_nat | within_share | single_token_margins | share_on_1_32_grid |
|---|---|---|---|---|---|---|---|---|
| 3.3 | Qwen2.5-Coder 0.5B Instruct | 9090 | 0 | 0.0000 | 301 | 0.0331 |  |  |
| 3.3 | Qwen2.5-Coder 1.5B Instruct | 9090 | 0 | 0.0000 | 443 | 0.0487 |  |  |
| 3.3 | Qwen2.5-Coder 3B Instruct | 9090 | 0 | 0.0000 | 494 | 0.0543 |  |  |
| 3.3 | Qwen2.5-Coder 7B Instruct | 9090 | 0 | 0.0000 | 415 | 0.0457 |  |  |
| 3.3 | Qwen2.5-Coder 14B Instruct | 9090 | 0 | 0.0000 | 383 | 0.0421 |  |  |
| 3.3 | Qwen2.5-Coder 32B Instruct | 9090 | 0 | 0.0000 | 381 | 0.0419 |  |  |
| 3.3 | Qwen2.5 72B Instruct | 9090 | 0 | 0.0000 | 365 | 0.0402 |  |  |
| 3.3 | DeepSeek-Coder 1.3B Instruct | 9090 | 0 | 0.0000 | 397 | 0.0437 |  |  |
| 3.3 | DeepSeek-Coder 33B Instruct | 9090 | 0 | 0.0000 | 664 | 0.0730 |  |  |
| 3.3 | Llama-3.2 1B Instruct | 9090 | 0 | 0.0000 | 348 | 0.0383 |  |  |
| 4 | OLMo 3 7B Instruct | 9090 | 85 | 0.0094 | 221 | 0.0243 | 6792 | 0.9230 |
| 4 | OLMo 3 32B Instruct | 9090 | 97 | 0.0107 | 213 | 0.0234 | 6792 | 0.9738 |
| 4 | OLMo 3 32B Think | 9090 | 71 | 0.0078 | 264 | 0.0290 | 6792 | 0.9576 |
| 4 | Qwen3-Coder 30B-A3B Instruct | 9090 | 141 | 0.0155 | 207 | 0.0228 | 6792 | 1.0000 |
| 4 | Qwen3.5 27B | 9090 | 162 | 0.0178 | 348 | 0.0383 | 6792 | 0.9778 |
| 4 | Qwen3.5 122B-A10B | 9090 | 28 | 0.0031 | 431 | 0.0474 | 6792 | 0.1780 |
| 4 | Qwen3.5 397B-A17B | 9090 | 167 | 0.0184 | 357 | 0.0393 | 6792 | 0.9988 |
| 4 | Gemma 4 31B | 9090 | 27 | 0.0030 | 91 | 0.0100 | 6162 | 0.7801 |
| 4 | DeepSeek-V4.1-Flash | 9090 | 0 | 0.0000 | 550 | 0.0605 | 4899 | 0.0000 |
| 4 | Llama 4 Scout | 9090 | 125 | 0.0138 | 190 | 0.0209 | 6687 | 0.9999 |
| 4 | Llama 4 Maverick | 9090 | 178 | 0.0196 | 244 | 0.0268 | 6687 | 0.9997 |
| 4 | Muse Spark Open | 9090 | 50 | 0.0055 | 718 | 0.0790 | 6687 | 0.0075 |
| 4 | Mistral Large 4 | 9090 | 47 | 0.0052 | 407 | 0.0448 | 6414 | 0.0069 |
| 4 | Devstral 2 123B | 9090 | 86 | 0.0095 | 413 | 0.0454 | 5772 | 0.9272 |
| 4 | gpt-oss-120b | 9090 | 48 | 0.0053 | 220 | 0.0242 | 6792 | 0.7958 |
| 4 | GLM-5.3-Flash | 9090 | 189 | 0.0208 | 430 | 0.0473 | 6792 | 0.9932 |
| 4 | GLM-5.2 | 9090 | 149 | 0.0164 | 334 | 0.0367 | 6792 | 1.0000 |
| 4 | MiniMax-M3 | 9090 | 153 | 0.0168 | 267 | 0.0294 | 6792 | 1.0000 |
| 4 | MiMo-V2.6-Flash | 9090 | 155 | 0.0171 | 387 | 0.0426 | 6792 | 0.9978 |
| 4 | MiMo-V2.6-Pro | 9090 | 187 | 0.0206 | 385 | 0.0424 | 6792 | 0.9993 |
| 4 | Hy4-Flash | 9090 | 0 | 0.0000 | 301 | 0.0331 | 6642 | 0.0002 |
| 4 | Hy4 | 9090 | 0 | 0.0000 | 442 | 0.0486 | 6642 | 0.0002 |
| 4 | Beam-1.0 | 9090 | 75 | 0.0083 | 644 | 0.0708 | 6792 | 0.0118 |
| 4 | Inkling-Small | 9090 | 81 | 0.0089 | 185 | 0.0204 | 6792 | 0.9954 |
| 4 | Qwen3 30B-A3B Instruct | 9090 | 230 | 0.0253 | 318 | 0.0350 | 6792 | 0.9825 |
| 4 | Qwen3 30B-A3B Thinking | 9090 | 216 | 0.0238 | 332 | 0.0365 | 6792 | 0.9707 |
| 4 | Qwen3 235B-A22B Instruct | 9090 | 70 | 0.0077 | 426 | 0.0469 | 6792 | 0.3276 |
| 4 | Qwen3 235B-A22B Thinking | 9090 | 69 | 0.0076 | 476 | 0.0524 | 6792 | 0.3102 |
| 4 | Inkling 2 Mini | 9090 | 68 | 0.0075 | 709 | 0.0780 | 7182 | 0.0096 |
| 4 | Inkling 2 Small | 9090 | 93 | 0.0102 | 851 | 0.0936 | 7182 | 0.0131 |
| 4 | Qwen4 35B-A3B | 9090 | 146 | 0.0161 | 304 | 0.0334 | 6792 | 0.9999 |
