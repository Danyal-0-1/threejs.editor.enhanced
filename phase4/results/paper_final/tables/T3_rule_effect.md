# Table 3. Rule effect: M(table) − M(control), the mean over lexicons of each lexicon's mean

Positive = the table moves the margin toward the correct spelling. 95% template-cluster bootstrap (the same resample applied to every lexicon), B = 2000.

| phase | model | grammar | control | mean_rule_effect | ci95 | excludes_zero |
|---|---|---|---|---|---|---|
| 3.3 | Qwen2.5-Coder 0.5B Instruct | dom | norule | 0.349 | +0.349 [+0.154, +0.581] | True |
| 3.3 | Qwen2.5-Coder 0.5B Instruct | dom | norule_lenmatched | 0.318 | +0.318 [+0.141, +0.525] | True |
| 3.3 | Qwen2.5-Coder 0.5B Instruct | blk | norule | 0.437 | +0.437 [+0.218, +0.658] | True |
| 3.3 | Qwen2.5-Coder 0.5B Instruct | blk | norule_lenmatched | 0.412 | +0.412 [+0.193, +0.623] | True |
| 3.3 | Qwen2.5-Coder 1.5B Instruct | dom | norule | 0.394 | +0.394 [+0.154, +0.646] | True |
| 3.3 | Qwen2.5-Coder 1.5B Instruct | dom | norule_lenmatched | 0.412 | +0.412 [+0.169, +0.663] | True |
| 3.3 | Qwen2.5-Coder 1.5B Instruct | blk | norule | 0.435 | +0.435 [+0.220, +0.662] | True |
| 3.3 | Qwen2.5-Coder 1.5B Instruct | blk | norule_lenmatched | 0.446 | +0.446 [+0.227, +0.677] | True |
| 3.3 | Qwen2.5-Coder 3B Instruct | dom | norule | 0.385 | +0.385 [+0.147, +0.643] | True |
| 3.3 | Qwen2.5-Coder 3B Instruct | dom | norule_lenmatched | 0.384 | +0.384 [+0.146, +0.640] | True |
| 3.3 | Qwen2.5-Coder 3B Instruct | blk | norule | 0.371 | +0.371 [+0.131, +0.617] | True |
| 3.3 | Qwen2.5-Coder 3B Instruct | blk | norule_lenmatched | 0.357 | +0.357 [+0.119, +0.608] | True |
| 3.3 | Qwen2.5-Coder 7B Instruct | dom | norule | 0.320 | +0.320 [+0.092, +0.561] | True |
| 3.3 | Qwen2.5-Coder 7B Instruct | dom | norule_lenmatched | 0.315 | +0.315 [+0.084, +0.556] | True |
| 3.3 | Qwen2.5-Coder 7B Instruct | blk | norule | 0.451 | +0.451 [+0.184, +0.741] | True |
| 3.3 | Qwen2.5-Coder 7B Instruct | blk | norule_lenmatched | 0.443 | +0.443 [+0.174, +0.734] | True |
| 3.3 | Qwen2.5-Coder 14B Instruct | dom | norule | 0.444 | +0.444 [+0.178, +0.731] | True |
| 3.3 | Qwen2.5-Coder 14B Instruct | dom | norule_lenmatched | 0.439 | +0.439 [+0.168, +0.724] | True |
| 3.3 | Qwen2.5-Coder 14B Instruct | blk | norule | 0.597 | +0.597 [+0.334, +0.880] | True |
| 3.3 | Qwen2.5-Coder 14B Instruct | blk | norule_lenmatched | 0.557 | +0.557 [+0.289, +0.842] | True |
| 3.3 | Qwen2.5-Coder 32B Instruct | dom | norule | 0.461 | +0.461 [+0.183, +0.753] | True |
| 3.3 | Qwen2.5-Coder 32B Instruct | dom | norule_lenmatched | 0.476 | +0.476 [+0.204, +0.779] | True |
| 3.3 | Qwen2.5-Coder 32B Instruct | blk | norule | 0.580 | +0.580 [+0.307, +0.857] | True |
| 3.3 | Qwen2.5-Coder 32B Instruct | blk | norule_lenmatched | 0.624 | +0.624 [+0.349, +0.902] | True |
| 3.3 | Qwen2.5 72B Instruct | dom | norule | 0.359 | +0.359 [+0.148, +0.592] | True |
| 3.3 | Qwen2.5 72B Instruct | dom | norule_lenmatched | 0.353 | +0.353 [+0.140, +0.587] | True |
| 3.3 | Qwen2.5 72B Instruct | blk | norule | 0.532 | +0.532 [+0.313, +0.753] | True |
| 3.3 | Qwen2.5 72B Instruct | blk | norule_lenmatched | 0.537 | +0.537 [+0.316, +0.757] | True |
| 3.3 | DeepSeek-Coder 1.3B Instruct | dom | norule | 0.465 | +0.465 [+0.252, +0.701] | True |
| 3.3 | DeepSeek-Coder 1.3B Instruct | dom | norule_lenmatched | 0.445 | +0.445 [+0.229, +0.687] | True |
| 3.3 | DeepSeek-Coder 1.3B Instruct | blk | norule | 0.162 | +0.162 [-0.039, +0.375] | False |
| 3.3 | DeepSeek-Coder 1.3B Instruct | blk | norule_lenmatched | 0.183 | +0.183 [-0.022, +0.401] | False |
| 3.3 | DeepSeek-Coder 33B Instruct | dom | norule | 0.337 | +0.337 [+0.132, +0.554] | True |
| 3.3 | DeepSeek-Coder 33B Instruct | dom | norule_lenmatched | 0.369 | +0.369 [+0.167, +0.578] | True |
| 3.3 | DeepSeek-Coder 33B Instruct | blk | norule | 0.351 | +0.351 [+0.144, +0.587] | True |
| 3.3 | DeepSeek-Coder 33B Instruct | blk | norule_lenmatched | 0.390 | +0.390 [+0.182, +0.626] | True |
| 3.3 | Llama-3.2 1B Instruct | dom | norule | 0.294 | +0.294 [+0.146, +0.449] | True |
| 3.3 | Llama-3.2 1B Instruct | dom | norule_lenmatched | 0.356 | +0.356 [+0.211, +0.517] | True |
| 3.3 | Llama-3.2 1B Instruct | blk | norule | 0.345 | +0.345 [+0.136, +0.552] | True |
| 3.3 | Llama-3.2 1B Instruct | blk | norule_lenmatched | 0.344 | +0.344 [+0.129, +0.556] | True |
| 4 | OLMo 3 7B Instruct | dom | norule | 0.845 | +0.845 [+0.616, +1.104] | True |
| 4 | OLMo 3 7B Instruct | dom | norule_lenmatched | 0.802 | +0.802 [+0.560, +1.076] | True |
| 4 | OLMo 3 7B Instruct | blk | norule | 0.772 | +0.772 [+0.493, +1.065] | True |
| 4 | OLMo 3 7B Instruct | blk | norule_lenmatched | 0.666 | +0.666 [+0.383, +0.949] | True |
| 4 | OLMo 3 32B Instruct | dom | norule | 0.798 | +0.798 [+0.427, +1.171] | True |
| 4 | OLMo 3 32B Instruct | dom | norule_lenmatched | 0.867 | +0.867 [+0.490, +1.246] | True |
| 4 | OLMo 3 32B Instruct | blk | norule | 0.856 | +0.856 [+0.495, +1.235] | True |
| 4 | OLMo 3 32B Instruct | blk | norule_lenmatched | 0.916 | +0.916 [+0.565, +1.294] | True |
| 4 | OLMo 3 32B Think | dom | norule | 0.488 | +0.488 [+0.223, +0.763] | True |
| 4 | OLMo 3 32B Think | dom | norule_lenmatched | 0.520 | +0.520 [+0.256, +0.806] | True |
| 4 | OLMo 3 32B Think | blk | norule | 0.612 | +0.612 [+0.325, +0.908] | True |
| 4 | OLMo 3 32B Think | blk | norule_lenmatched | 0.649 | +0.649 [+0.363, +0.943] | True |
| 4 | Qwen3-Coder 30B-A3B Instruct | dom | norule | 0.545 | +0.545 [+0.252, +0.867] | True |
| 4 | Qwen3-Coder 30B-A3B Instruct | dom | norule_lenmatched | 0.538 | +0.538 [+0.235, +0.864] | True |
| 4 | Qwen3-Coder 30B-A3B Instruct | blk | norule | 0.742 | +0.742 [+0.432, +1.069] | True |
| 4 | Qwen3-Coder 30B-A3B Instruct | blk | norule_lenmatched | 0.767 | +0.767 [+0.442, +1.108] | True |
| 4 | Qwen3.5 27B | dom | norule | 0.485 | +0.485 [+0.276, +0.707] | True |
| 4 | Qwen3.5 27B | dom | norule_lenmatched | 0.487 | +0.487 [+0.286, +0.703] | True |
| 4 | Qwen3.5 27B | blk | norule | 0.433 | +0.433 [+0.225, +0.645] | True |
| 4 | Qwen3.5 27B | blk | norule_lenmatched | 0.434 | +0.434 [+0.216, +0.648] | True |
| 4 | Qwen3.5 122B-A10B | dom | norule | 0.497 | +0.497 [+0.316, +0.677] | True |
| 4 | Qwen3.5 122B-A10B | dom | norule_lenmatched | 0.464 | +0.464 [+0.274, +0.652] | True |
| 4 | Qwen3.5 122B-A10B | blk | norule | 0.546 | +0.546 [+0.324, +0.781] | True |
| 4 | Qwen3.5 122B-A10B | blk | norule_lenmatched | 0.544 | +0.544 [+0.322, +0.779] | True |
| 4 | Qwen3.5 397B-A17B | dom | norule | 0.422 | +0.422 [+0.221, +0.620] | True |
| 4 | Qwen3.5 397B-A17B | dom | norule_lenmatched | 0.441 | +0.441 [+0.234, +0.648] | True |
| 4 | Qwen3.5 397B-A17B | blk | norule | 0.537 | +0.537 [+0.327, +0.765] | True |
| 4 | Qwen3.5 397B-A17B | blk | norule_lenmatched | 0.553 | +0.553 [+0.333, +0.778] | True |
| 4 | Gemma 4 31B | dom | norule | 0.665 | +0.665 [+0.164, +1.182] | True |
| 4 | Gemma 4 31B | dom | norule_lenmatched | 0.424 | +0.424 [-0.099, +0.976] | False |
| 4 | Gemma 4 31B | blk | norule | 0.485 | +0.485 [-0.026, +0.998] | False |
| 4 | Gemma 4 31B | blk | norule_lenmatched | 0.330 | +0.330 [-0.205, +0.835] | False |
| 4 | DeepSeek-V4.1-Flash | dom | norule | 0.336 | +0.336 [+0.161, +0.520] | True |
| 4 | DeepSeek-V4.1-Flash | dom | norule_lenmatched | 0.345 | +0.345 [+0.172, +0.520] | True |
| 4 | DeepSeek-V4.1-Flash | blk | norule | 0.452 | +0.452 [+0.240, +0.661] | True |
| 4 | DeepSeek-V4.1-Flash | blk | norule_lenmatched | 0.423 | +0.423 [+0.219, +0.639] | True |
| 4 | Llama 4 Scout | dom | norule | 0.923 | +0.923 [+0.561, +1.308] | True |
| 4 | Llama 4 Scout | dom | norule_lenmatched | 0.895 | +0.895 [+0.545, +1.272] | True |
| 4 | Llama 4 Scout | blk | norule | 1.102 | +1.102 [+0.778, +1.437] | True |
| 4 | Llama 4 Scout | blk | norule_lenmatched | 1.146 | +1.146 [+0.829, +1.479] | True |
| 4 | Llama 4 Maverick | dom | norule | 0.882 | +0.882 [+0.613, +1.175] | True |
| 4 | Llama 4 Maverick | dom | norule_lenmatched | 0.955 | +0.955 [+0.667, +1.247] | True |
| 4 | Llama 4 Maverick | blk | norule | 1.014 | +1.014 [+0.663, +1.368] | True |
| 4 | Llama 4 Maverick | blk | norule_lenmatched | 1.107 | +1.107 [+0.740, +1.491] | True |
| 4 | Muse Spark Open | dom | norule | 0.234 | +0.234 [+0.092, +0.375] | True |
| 4 | Muse Spark Open | dom | norule_lenmatched | 0.194 | +0.194 [+0.055, +0.333] | True |
| 4 | Muse Spark Open | blk | norule | 0.307 | +0.307 [+0.168, +0.454] | True |
| 4 | Muse Spark Open | blk | norule_lenmatched | 0.308 | +0.308 [+0.170, +0.450] | True |
| 4 | Mistral Large 4 | dom | norule | 0.451 | +0.451 [-0.013, +0.905] | False |
| 4 | Mistral Large 4 | dom | norule_lenmatched | 0.522 | +0.522 [+0.056, +1.004] | True |
| 4 | Mistral Large 4 | blk | norule | 0.888 | +0.888 [+0.460, +1.352] | True |
| 4 | Mistral Large 4 | blk | norule_lenmatched | 0.835 | +0.835 [+0.365, +1.327] | True |
| 4 | Devstral 2 123B | dom | norule | 0.269 | +0.269 [+0.136, +0.410] | True |
| 4 | Devstral 2 123B | dom | norule_lenmatched | 0.246 | +0.246 [+0.115, +0.380] | True |
| 4 | Devstral 2 123B | blk | norule | 0.350 | +0.350 [+0.187, +0.537] | True |
| 4 | Devstral 2 123B | blk | norule_lenmatched | 0.340 | +0.340 [+0.172, +0.524] | True |
| 4 | gpt-oss-120b | dom | norule | 0.168 | +0.168 [-0.002, +0.358] | False |
| 4 | gpt-oss-120b | dom | norule_lenmatched | 0.183 | +0.183 [+0.030, +0.357] | True |
| 4 | gpt-oss-120b | blk | norule | 0.196 | +0.196 [+0.001, +0.404] | True |
| 4 | gpt-oss-120b | blk | norule_lenmatched | 0.141 | +0.141 [-0.033, +0.329] | False |
| 4 | GLM-5.3-Flash | dom | norule | 0.196 | +0.196 [+0.045, +0.353] | True |
| 4 | GLM-5.3-Flash | dom | norule_lenmatched | 0.188 | +0.188 [+0.052, +0.334] | True |
| 4 | GLM-5.3-Flash | blk | norule | 0.275 | +0.275 [+0.121, +0.435] | True |
| 4 | GLM-5.3-Flash | blk | norule_lenmatched | 0.248 | +0.248 [+0.100, +0.408] | True |
| 4 | GLM-5.2 | dom | norule | 0.422 | +0.422 [+0.244, +0.612] | True |
| 4 | GLM-5.2 | dom | norule_lenmatched | 0.442 | +0.442 [+0.257, +0.639] | True |
| 4 | GLM-5.2 | blk | norule | 0.315 | +0.315 [+0.122, +0.518] | True |
| 4 | GLM-5.2 | blk | norule_lenmatched | 0.307 | +0.307 [+0.117, +0.510] | True |
| 4 | MiniMax-M3 | dom | norule | 0.495 | +0.495 [+0.268, +0.723] | True |
| 4 | MiniMax-M3 | dom | norule_lenmatched | 0.469 | +0.469 [+0.238, +0.705] | True |
| 4 | MiniMax-M3 | blk | norule | 0.470 | +0.470 [+0.240, +0.729] | True |
| 4 | MiniMax-M3 | blk | norule_lenmatched | 0.484 | +0.484 [+0.262, +0.739] | True |
| 4 | MiMo-V2.6-Flash | dom | norule | 0.475 | +0.475 [+0.296, +0.663] | True |
| 4 | MiMo-V2.6-Flash | dom | norule_lenmatched | 0.477 | +0.477 [+0.317, +0.641] | True |
| 4 | MiMo-V2.6-Flash | blk | norule | 0.433 | +0.433 [+0.260, +0.608] | True |
| 4 | MiMo-V2.6-Flash | blk | norule_lenmatched | 0.510 | +0.510 [+0.356, +0.677] | True |
| 4 | MiMo-V2.6-Pro | dom | norule | 0.470 | +0.470 [+0.322, +0.615] | True |
| 4 | MiMo-V2.6-Pro | dom | norule_lenmatched | 0.469 | +0.469 [+0.327, +0.611] | True |
| 4 | MiMo-V2.6-Pro | blk | norule | 0.494 | +0.494 [+0.342, +0.642] | True |
| 4 | MiMo-V2.6-Pro | blk | norule_lenmatched | 0.446 | +0.446 [+0.293, +0.608] | True |
| 4 | Hy4-Flash | dom | norule | 1.060 | +1.060 [+0.787, +1.357] | True |
| 4 | Hy4-Flash | dom | norule_lenmatched | 1.022 | +1.022 [+0.740, +1.323] | True |
| 4 | Hy4-Flash | blk | norule | 1.346 | +1.346 [+1.020, +1.693] | True |
| 4 | Hy4-Flash | blk | norule_lenmatched | 1.379 | +1.379 [+1.067, +1.718] | True |
| 4 | Hy4 | dom | norule | 0.808 | +0.808 [+0.527, +1.106] | True |
| 4 | Hy4 | dom | norule_lenmatched | 0.775 | +0.775 [+0.505, +1.068] | True |
| 4 | Hy4 | blk | norule | 0.704 | +0.704 [+0.422, +1.014] | True |
| 4 | Hy4 | blk | norule_lenmatched | 0.654 | +0.654 [+0.358, +0.966] | True |
| 4 | Beam-1.0 | dom | norule | 0.380 | +0.380 [+0.234, +0.535] | True |
| 4 | Beam-1.0 | dom | norule_lenmatched | 0.395 | +0.395 [+0.248, +0.548] | True |
| 4 | Beam-1.0 | blk | norule | 0.360 | +0.360 [+0.190, +0.525] | True |
| 4 | Beam-1.0 | blk | norule_lenmatched | 0.367 | +0.367 [+0.200, +0.538] | True |
| 4 | Inkling-Small | dom | norule | 0.964 | +0.964 [+0.758, +1.196] | True |
| 4 | Inkling-Small | dom | norule_lenmatched | 0.995 | +0.995 [+0.785, +1.233] | True |
| 4 | Inkling-Small | blk | norule | 0.951 | +0.951 [+0.716, +1.200] | True |
| 4 | Inkling-Small | blk | norule_lenmatched | 1.013 | +1.013 [+0.762, +1.269] | True |
| 4 | Qwen3 30B-A3B Instruct | dom | norule | 0.309 | +0.309 [+0.063, +0.548] | True |
| 4 | Qwen3 30B-A3B Instruct | dom | norule_lenmatched | 0.331 | +0.331 [+0.102, +0.558] | True |
| 4 | Qwen3 30B-A3B Instruct | blk | norule | 0.383 | +0.383 [+0.151, +0.621] | True |
| 4 | Qwen3 30B-A3B Instruct | blk | norule_lenmatched | 0.376 | +0.376 [+0.148, +0.601] | True |
| 4 | Qwen3 30B-A3B Thinking | dom | norule | 0.287 | +0.287 [+0.077, +0.501] | True |
| 4 | Qwen3 30B-A3B Thinking | dom | norule_lenmatched | 0.272 | +0.272 [+0.072, +0.480] | True |
| 4 | Qwen3 30B-A3B Thinking | blk | norule | 0.333 | +0.333 [+0.125, +0.543] | True |
| 4 | Qwen3 30B-A3B Thinking | blk | norule_lenmatched | 0.326 | +0.326 [+0.124, +0.536] | True |
| 4 | Qwen3 235B-A22B Instruct | dom | norule | 0.616 | +0.616 [+0.378, +0.869] | True |
| 4 | Qwen3 235B-A22B Instruct | dom | norule_lenmatched | 0.577 | +0.577 [+0.344, +0.824] | True |
| 4 | Qwen3 235B-A22B Instruct | blk | norule | 0.519 | +0.519 [+0.246, +0.791] | True |
| 4 | Qwen3 235B-A22B Instruct | blk | norule_lenmatched | 0.576 | +0.576 [+0.318, +0.837] | True |
| 4 | Qwen3 235B-A22B Thinking | dom | norule | 0.481 | +0.481 [+0.261, +0.706] | True |
| 4 | Qwen3 235B-A22B Thinking | dom | norule_lenmatched | 0.481 | +0.481 [+0.266, +0.708] | True |
| 4 | Qwen3 235B-A22B Thinking | blk | norule | 0.463 | +0.463 [+0.228, +0.698] | True |
| 4 | Qwen3 235B-A22B Thinking | blk | norule_lenmatched | 0.511 | +0.511 [+0.282, +0.744] | True |
| 4 | Inkling 2 Mini | dom | norule | 0.413 | +0.413 [+0.262, +0.568] | True |
| 4 | Inkling 2 Mini | dom | norule_lenmatched | 0.417 | +0.417 [+0.269, +0.575] | True |
| 4 | Inkling 2 Mini | blk | norule | 0.473 | +0.473 [+0.294, +0.673] | True |
| 4 | Inkling 2 Mini | blk | norule_lenmatched | 0.425 | +0.425 [+0.239, +0.630] | True |
| 4 | Inkling 2 Small | dom | norule | 0.504 | +0.504 [+0.373, +0.645] | True |
| 4 | Inkling 2 Small | dom | norule_lenmatched | 0.498 | +0.498 [+0.376, +0.629] | True |
| 4 | Inkling 2 Small | blk | norule | 0.681 | +0.681 [+0.512, +0.858] | True |
| 4 | Inkling 2 Small | blk | norule_lenmatched | 0.626 | +0.626 [+0.463, +0.792] | True |
| 4 | Qwen4 35B-A3B | dom | norule | 0.446 | +0.446 [+0.256, +0.650] | True |
| 4 | Qwen4 35B-A3B | dom | norule_lenmatched | 0.403 | +0.403 [+0.212, +0.597] | True |
| 4 | Qwen4 35B-A3B | blk | norule | 0.588 | +0.588 [+0.402, +0.783] | True |
| 4 | Qwen4 35B-A3B | blk | norule_lenmatched | 0.548 | +0.548 [+0.359, +0.746] | True |
