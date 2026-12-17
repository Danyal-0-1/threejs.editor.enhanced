# Table 4. Worked examples to switch: Kaplan-Meier median over sites wrong with none

Exported by each run (csv/kstar_survival.csv). 'Never switched' = censored at 32 examples. Not measured: Muse Spark Open (its deployment returned no log-probabilities for the first 1,024 tokens of any longer prompt, so the ladder's prompts (up to 32 worked examples) could not be scored).

| phase | model | grammar | initially_wrong | switched | never_switched | km_median | ci95 |
|---|---|---|---|---|---|---|---|
| 3.3 | Qwen2.5-Coder 0.5B Instruct | dom | 88 | 77 | 11 | 4.52522 | [1.58371, 12.7504] |
| 3.3 | Qwen2.5-Coder 0.5B Instruct | blk | 102 | 81 | 21 | 8.74181 | [3.50304, 12.1302] |
| 3.3 | Qwen2.5-Coder 1.5B Instruct | dom | 87 | 73 | 14 | 3.80592 | [1.22746, 6.54455] |
| 3.3 | Qwen2.5-Coder 1.5B Instruct | blk | 103 | 76 | 27 | 9.24575 | [3.88431, 13.3699] |
| 3.3 | Qwen2.5-Coder 3B Instruct | dom | 99 | 71 | 28 | 3.19036 | [1.25331, 8.78441] |
| 3.3 | Qwen2.5-Coder 3B Instruct | blk | 112 | 80 | 32 | 6.17789 | [2.57525, 16.3262] |
| 3.3 | Qwen2.5-Coder 7B Instruct | dom | 115 | 100 | 15 | 2.1184 | [1.27496, 5.47815] |
| 3.3 | Qwen2.5-Coder 7B Instruct | blk | 105 | 78 | 27 | 10.5342 | [4.64988, 18.4874] |
| 3.3 | Qwen2.5-Coder 14B Instruct | dom | 111 | 95 | 16 | 3.21038 | [2.4807, 5.99424] |
| 3.3 | Qwen2.5-Coder 14B Instruct | blk | 102 | 87 | 15 | 5.95287 | [1.95502, 10.294] |
| 3.3 | Qwen2.5-Coder 32B Instruct | dom | 86 | 68 | 18 | 1.78338 | [1.2297, 3.97205] |
| 3.3 | Qwen2.5-Coder 32B Instruct | blk | 86 | 69 | 17 | 3.60567 | [1.75283, 9.93231] |
| 3.3 | Qwen2.5 72B Instruct | dom | 89 | 68 | 21 | 4.19518 | [2.0833, 6.924] |
| 3.3 | Qwen2.5 72B Instruct | blk | 97 | 69 | 28 | 11.2236 | [7.23467, 19.0616] |
| 3.3 | DeepSeek-Coder 1.3B Instruct | dom | 104 | 88 | 16 | 3.57518 | [1.76797, 7.12379] |
| 3.3 | DeepSeek-Coder 1.3B Instruct | blk | 109 | 89 | 20 | 5.90649 | [3.16953, 11.9938] |
| 3.3 | DeepSeek-Coder 33B Instruct | dom | 98 | 85 | 13 | 3.07736 | [1.88485, 4.75315] |
| 3.3 | DeepSeek-Coder 33B Instruct | blk | 98 | 86 | 12 | 3.46877 | [1.97362, 6.8135] |
| 3.3 | Llama-3.2 1B Instruct | dom | 102 | 96 | 6 | 1.53508 | [0.874, 3.01746] |
| 3.3 | Llama-3.2 1B Instruct | blk | 102 | 84 | 18 | 3.15073 | [1.38536, 13.2868] |
| 4 | OLMo 3 7B Instruct | dom | 90 | 57 | 33 | 7.27273 | [3.33032, 31.4667] |
| 4 | OLMo 3 7B Instruct | blk | 102 | 71 | 31 | 12.0635 | [6.5, 17.7143] |
| 4 | OLMo 3 32B Instruct | dom | 85 | 65 | 20 | 3.83871 | [2.2069, 9.55552] |
| 4 | OLMo 3 32B Instruct | blk | 101 | 71 | 30 | 12.7379 | [6.5, 24.8889] |
| 4 | OLMo 3 32B Think | dom | 93 | 66 | 27 | 5.38912 | [2.83076, 11.5553] |
| 4 | OLMo 3 32B Think | blk | 97 | 68 | 29 | 15.3333 | [11.4167, 29.9759] |
| 4 | Qwen3-Coder 30B-A3B Instruct | dom | 99 | 82 | 17 | 3.71429 | [1.33333, 7.57895] |
| 4 | Qwen3-Coder 30B-A3B Instruct | blk | 92 | 65 | 27 | 5.0566 | [3.0, 14.7692] |
| 4 | Qwen3.5 27B | dom | 72 | 63 | 9 | 1.83314 | [1.34483, 3.16] |
| 4 | Qwen3.5 27B | blk | 83 | 68 | 15 | 1.89474 | [1.39884, 9.06161] |
| 4 | Qwen3.5 122B-A10B | dom | 75 | 55 | 20 | 6.12683 | [2.34144, 12.7786] |
| 4 | Qwen3.5 122B-A10B | blk | 88 | 70 | 18 | 5.74726 | [2.33704, 7.7957] |
| 4 | Qwen3.5 397B-A17B | dom | 78 | 65 | 13 | 4.38846 | [1.42424, 9.33333] |
| 4 | Qwen3.5 397B-A17B | blk | 87 | 65 | 22 | 10.6918 | [5.87888, 14.303] |
| 4 | Gemma 4 31B | dom | 109 | 106 | 3 | 1.67941 | [1.2865, 3.16923] |
| 4 | Gemma 4 31B | blk | 104 | 94 | 10 | 2.57987 | [1.65503, 4.02755] |
| 4 | DeepSeek-V4.1-Flash | dom | 89 | 77 | 12 | 2.43465 | [1.54374, 4.95657] |
| 4 | DeepSeek-V4.1-Flash | blk | 96 | 82 | 14 | 5.4269 | [3.04933, 11.2534] |
| 4 | Llama 4 Scout | dom | 89 | 67 | 22 | 4.66667 | [1.75, 10] |
| 4 | Llama 4 Scout | blk | 96 | 63 | 33 | 8.72727 | [2.66667, 20.7697] |
| 4 | Llama 4 Maverick | dom | 76 | 63 | 13 | 8 | [3.14286, 12.8] |
| 4 | Llama 4 Maverick | blk | 104 | 87 | 17 | 9.44144 | [5.6, 13.5385] |
| 4 | Muse Spark Open | dom |  |  |  | not measured |  |
| 4 | Muse Spark Open | blk |  |  |  | not measured |  |
| 4 | Mistral Large 4 | dom | 81 | 74 | 7 | 1.67158 | [1.04345, 2.58004] |
| 4 | Mistral Large 4 | blk | 96 | 80 | 16 | 1.99272 | [1.06399, 4.35355] |
| 4 | Devstral 2 123B | dom | 88 | 71 | 17 | 5.68421 | [2.33333, 10.6667] |
| 4 | Devstral 2 123B | blk | 95 | 78 | 17 | 8.4 | [3.13433, 12.5091] |
| 4 | gpt-oss-120b | dom | 99 | 44 | 55 | NOT REACHED | [, ] |
| 4 | gpt-oss-120b | blk | 105 | 35 | 70 | NOT REACHED | [, ] |
| 4 | GLM-5.3-Flash | dom | 86 | 82 | 4 | 2.18182 | [1.33414, 6] |
| 4 | GLM-5.3-Flash | blk | 107 | 100 | 7 | 3.61586 | [1.875, 7.1] |
| 4 | GLM-5.2 | dom | 94 | 83 | 11 | 2.22222 | [1.72727, 3.55556] |
| 4 | GLM-5.2 | blk | 102 | 86 | 16 | 3.28571 | [1.84505, 9.11628] |
| 4 | MiniMax-M3 | dom | 90 | 83 | 7 | 1.77698 | [1.2, 3.60068] |
| 4 | MiniMax-M3 | blk | 107 | 94 | 13 | 3.75011 | [1.99789, 8] |
| 4 | MiMo-V2.6-Flash | dom | 84 | 74 | 10 | 1.71429 | [1.53571, 2.71845] |
| 4 | MiMo-V2.6-Flash | blk | 85 | 73 | 12 | 3.91735 | [1.69697, 9.01587] |
| 4 | MiMo-V2.6-Pro | dom | 70 | 61 | 9 | 3.87498 | [1.79464, 10.5707] |
| 4 | MiMo-V2.6-Pro | blk | 80 | 70 | 10 | 6.70968 | [1.375, 9.32597] |
| 4 | Hy4-Flash | dom | 78 | 70 | 8 | 3.01105 | [1.75844, 7.14466] |
| 4 | Hy4-Flash | blk | 84 | 64 | 20 | 9.78918 | [5.22879, 15.1762] |
| 4 | Hy4 | dom | 73 | 63 | 10 | 1.09778 | [0.902233, 1.99262] |
| 4 | Hy4 | blk | 84 | 73 | 11 | 3.64175 | [1.9687, 5.68491] |
| 4 | Beam-1.0 | dom | 101 | 90 | 11 | 2.66458 | [1.79471, 3.7252] |
| 4 | Beam-1.0 | blk | 102 | 92 | 10 | 3.44573 | [2.14641, 8.55523] |
| 4 | Inkling-Small | dom | 92 | 74 | 18 | 2.90909 | [1.64706, 7.99995] |
| 4 | Inkling-Small | blk | 93 | 66 | 27 | 9.11628 | [6, 16] |
| 4 | Qwen3 30B-A3B Instruct | dom | 108 | 85 | 23 | 5.84615 | [3.42857, 8] |
| 4 | Qwen3 30B-A3B Instruct | blk | 111 | 88 | 23 | 6.90909 | [4, 10.5] |
| 4 | Qwen3 30B-A3B Thinking | dom | 109 | 85 | 24 | 4.13333 | [1.97107, 9.14286] |
| 4 | Qwen3 30B-A3B Thinking | blk | 111 | 88 | 23 | 7.56245 | [2.66667, 13.0909] |
| 4 | Qwen3 235B-A22B Instruct | dom | 101 | 88 | 13 | 4.74999 | [1.817, 7.42857] |
| 4 | Qwen3 235B-A22B Instruct | blk | 112 | 94 | 18 | 5.4377 | [1.89474, 10.1493] |
| 4 | Qwen3 235B-A22B Thinking | dom | 95 | 87 | 8 | 2.78202 | [1.49549, 5.70381] |
| 4 | Qwen3 235B-A22B Thinking | blk | 108 | 94 | 14 | 8 | [4.60248, 12] |
| 4 | Inkling 2 Mini | dom | 97 | 91 | 6 | 1.94253 | [1.34879, 3.08332] |
| 4 | Inkling 2 Mini | blk | 86 | 74 | 12 | 3.65863 | [1.9573, 8.55205] |
| 4 | Inkling 2 Small | dom | 74 | 61 | 13 | 2.20335 | [1.24688, 6.88128] |
| 4 | Inkling 2 Small | blk | 81 | 69 | 12 | 3.62228 | [1.87694, 8.43549] |
| 4 | Qwen4 35B-A3B | dom | 82 | 68 | 14 | 1.6 | [0.932428, 3.66632] |
| 4 | Qwen4 35B-A3B | blk | 100 | 79 | 21 | 6.82353 | [2.50517, 11] |
