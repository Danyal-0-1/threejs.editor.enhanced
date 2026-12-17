# Table 1. The models

Phase 3.3: its 10 instruct models (base models are not comparable: every served model is post-trained). Phase 4: the 31 served models, pinned to the deployment that answered. Sizes are total parameters; active_B is a mixture of experts' active parameters.

| phase | model | id | family | parameters_B | active_B | served_precision | revision_or_deployment | tokenizer_id | pinned_utc |
|---|---|---|---|---|---|---|---|---|---|
| 3.3 | Qwen2.5-Coder 0.5B Instruct | Qwen/Qwen2.5-Coder-0.5B-Instruct | Qwen2.5-Coder | 0.5 |  | bf16 + fp32 head | ea3f2471cf1b1f0db85067f1ef93848e38e88c25 | cc349caf59f0697a |  |
| 3.3 | Qwen2.5-Coder 1.5B Instruct | Qwen/Qwen2.5-Coder-1.5B-Instruct | Qwen2.5-Coder | 1.5 |  | bf16 + fp32 head | 2e1fd397ee46e1388853d2af2c993145b0f1098a | cc349caf59f0697a |  |
| 3.3 | Qwen2.5-Coder 3B Instruct | Qwen/Qwen2.5-Coder-3B-Instruct | Qwen2.5-Coder | 3 |  | bf16 + fp32 head | 488639f1ff808d1d3d0ba301aef8c11461451ec5 | cc349caf59f0697a |  |
| 3.3 | Qwen2.5-Coder 7B Instruct | Qwen/Qwen2.5-Coder-7B-Instruct | Qwen2.5-Coder | 7 |  | bf16 + fp32 head | c03e6d358207e414f1eca0bb1891e29f1db0e242 | cc349caf59f0697a |  |
| 3.3 | Qwen2.5-Coder 14B Instruct | Qwen/Qwen2.5-Coder-14B-Instruct | Qwen2.5-Coder | 14 |  | bf16 + fp32 head | aedcc2d42b622764e023cf882b6652e646b95671 | cc349caf59f0697a |  |
| 3.3 | Qwen2.5-Coder 32B Instruct | Qwen/Qwen2.5-Coder-32B-Instruct | Qwen2.5-Coder | 32 |  | bf16 + fp32 head | 381fc969f78efac66bc87ff7ddeadb7e73c218a7 | cc349caf59f0697a |  |
| 3.3 | Qwen2.5 72B Instruct | Qwen/Qwen2.5-72B-Instruct | Qwen2.5 | 72 |  | bf16 + fp32 head | 495f39366efef23836d0cfae4fbe635880d2be31 | cc349caf59f0697a |  |
| 3.3 | DeepSeek-Coder 1.3B Instruct | deepseek-ai/deepseek-coder-1.3b-instruct | DeepSeek-Coder | 1.3 |  | bf16 + fp32 head | e063262dac8366fc1f28a4da0ff3c50ea66259ca | 14807840df2fdd25 |  |
| 3.3 | DeepSeek-Coder 33B Instruct | deepseek-ai/deepseek-coder-33b-instruct | DeepSeek-Coder | 33 |  | bf16 + fp32 head | 61dc97b922b13995e7f83b7c8397701dbf9cfd4c | 14807840df2fdd25 |  |
| 3.3 | Llama-3.2 1B Instruct | meta-llama/Llama-3.2-1B-Instruct | Llama-3.2 | 1 |  | bf16 + fp32 head | 9213176726f574b556790deb65791e0c5aa438b6 | 67fafbd7a0a1cb59 |  |
| 4 | OLMo 3 7B Instruct | asu-rc/olmo3-7b-instruct | OLMo 3 | 7 |  |  | olmo3-7b-instruct@vllm-0.26.0-9c8d2749 | api-4d65007203f3c81b | 2026-10-23T19:04:45+00:00 |
| 4 | OLMo 3 32B Instruct | asu-rc/olmo3-32b-instruct | OLMo 3 | 32 |  |  | olmo3-32b-instruct@vllm-0.26.0-e58ad632 | api-4d65007203f3c81b | 2026-10-23T19:11:48+00:00 |
| 4 | OLMo 3 32B Think | asu-rc/olmo3-32b-think | OLMo 3 | 32 |  |  | olmo3-32b-think@vllm-0.26.0-c1dad0c2 | api-4d65007203f3c81b | 2026-10-23T19:11:49+00:00 |
| 4 | Qwen3-Coder 30B-A3B Instruct | asu-rc/qwen3-coder-30b-a3b-instruct | Qwen3-Coder | 30 | 3 | bf16 | qwen3-coder-30b-a3b-instruct@vllm-0.26.0-9d422224 | api-40c4f55acb581b43 | 2026-10-23T19:11:50+00:00 |
| 4 | Qwen3.5 27B | asu-rc/qwen35-27b | Qwen3.5 | 27 |  | fp8 | qwen35-27b-fp8@vllm-0.26.0-5c5b7be4 | api-2bef010c1e74ec28 | 2026-10-23T19:11:50+00:00 |
| 4 | Qwen3.5 122B-A10B | asu-rc/qwen35-122b-a10b | Qwen3.5 | 122 | 10 | fp8 | qwen35-122b-a10b-fp8@vllm-0.26.0-tp4-ep-39012ab1 | api-2bef010c1e74ec28 | 2026-10-23T19:11:50+00:00 |
| 4 | Qwen3.5 397B-A17B | asu-rc/qwen35-397b-a17b | Qwen3.5 | 397 | 17 | fp8 | qwen35-397b-a17b-fp8@vllm-0.28.1rc1.dev944+gced6857af-tp8-ep-448245c1 | api-2bef010c1e74ec28 | 2026-10-23T19:11:51+00:00 |
| 4 | Gemma 4 31B | asu-rc/gemma4-31b-it | Gemma 4 | 31 |  | bf16 | gemma4-31b-it@vllm-0.26.0-tp4-0e321782 | api-8d6e58ef2e8bdb6c | 2026-10-23T19:11:48+00:00 |
| 4 | DeepSeek-V4.1-Flash | asu-rc/deepseek-v4-1-flash | DeepSeek-V4.1 | 550 |  | mxfp4 | deepseek-v4-1-flash@vllm-0.28.1rc1.dev944+gced6857af-tp8-ep-d26393b7 | api-1f62b89657270241 | 2026-10-23T19:11:47+00:00 |
| 4 | Llama 4 Scout | asu-rc/llama4-scout-17b | Llama 4 | 109 | 17 | bf16 | llama4-scout-17b@vllm-0.26.0-tp4-8564d540 | api-e9d6b9ee35456536 | 2026-12-15T15:59:20+00:00 |
| 4 | Llama 4 Maverick | asu-rc/llama4-maverick-17b | Llama 4 | 400 | 17 | fp8 | llama4-maverick-17b@vllm-0.26.0-tp8-e0772fe6 | api-e9d6b9ee35456536 | 2026-12-10T16:17:23+00:00 |
| 4 | Muse Spark Open | asu-rc/muse-spark-open | Muse | 816 | 42 | mxfp4 | muse-spark-open@vllm-0.28.1rc1.dev944+gced6857af-tp8-ep-e79ecb3e | api-e9d6b9ee35456536 | 2026-12-10T16:17:25+00:00 |
| 4 | Mistral Large 4 | asu-rc/mistral-large-4 | Mistral Large | 1000 | 52 | mxfp4 | mistral-large-4@vllm-0.28.1rc1.dev944+gced6857af-tp8-b9cb44a1 | api-534d9aa8a7aa8f1b | 2026-12-10T16:17:25+00:00 |
| 4 | Devstral 2 123B | asu-rc/devstral2-123b | Devstral 2 | 123 |  | fp8 | devstral2-123b@vllm-0.26.0-tp4-03aca09a | api-d969b69eed08138d | 2026-12-10T16:16:39+00:00 |
| 4 | gpt-oss-120b | asu-rc/gpt-oss-120b | gpt-oss | 117 | 5.1 | mxfp4 | gpt-oss-120b@vllm-0.26.0-tp2-ep-bb0b8bb2 | api-ef08fff3d1faf7ac | 2026-12-10T16:17:21+00:00 |
| 4 | GLM-5.3-Flash | asu-rc/glm-5-3-flash | GLM-5 | 320 | 18 | fp8 | glm-5-3-flash@vllm-0.26.0-tp8-ep-bace338f | api-8e8cc3968b99e84a | 2026-12-15T15:59:19+00:00 |
| 4 | GLM-5.2 | asu-rc/glm-5-2 | GLM-5 | 740 |  | mxfp4 | glm-5-2-mxfp4@vllm-0.24.0-tp8-ep-47925532 | api-8e8cc3968b99e84a | 2026-12-15T15:59:18+00:00 |
| 4 | MiniMax-M3 | asu-rc/minimax-m3 | MiniMax | 427 | 23 | mxfp4 | minimax-m3-mxfp4@vllm-0.26.0-tp8-ep-cfb608a2 | api-c2163c96e043f0a9 | 2026-12-10T16:17:24+00:00 |
| 4 | MiMo-V2.6-Flash | asu-rc/mimo-v2-6-flash | MiMo-V2 | 309 | 15 | mxfp4 | mimo-v2-6-flash@vllm-0.28.1rc1.dev944+gced6857af-tp8-67558d72 | api-40c4f55acb581b43 | 2026-12-15T15:59:20+00:00 |
| 4 | MiMo-V2.6-Pro | asu-rc/mimo-v2-6-pro | MiMo-V2 | 1000 | 42 | mxfp4 | mimo-v2-6-pro@vllm-0.28.1rc1.dev944+gced6857af-tp8-a01bdaf7 | api-40c4f55acb581b43 | 2026-12-10T16:17:23+00:00 |
| 4 | Hy4-Flash | asu-rc/hy4-flash | Hy4 | 220 | 12 | fp8 | hy4-flash@vllm-0.28.1rc1.dev944+gced6857af-tp8-7a1ab75e | api-62db8e108d8fcc59 | 2026-12-15T15:59:20+00:00 |
| 4 | Hy4 | asu-rc/hy4 | Hy4 | 770 | 49 | mxfp4 | hy4@vllm-0.28.1rc1.dev944+gced6857af-tp8-db1bbf79 | api-62db8e108d8fcc59 | 2026-12-10T16:17:22+00:00 |
| 4 | Beam-1.0 | asu-rc/beam-1-0 | Beam | 501 | 23 | fp8 | beam-1-0@vllm-0.28.1rc1.dev944+gced6857af-tp8-ep-8aa24f7f | api-40c4f55acb581b43 | 2026-12-10T16:16:39+00:00 |
| 4 | Inkling-Small | asu-rc/inkling-small | Inkling | 276 | 12 | bf16 | inkling-small@vllm-0.28.1rc1.dev944+gced6857af-tp8-620895d4 | api-ef08fff3d1faf7ac | 2026-12-10T16:17:23+00:00 |
| 4 | Qwen3 30B-A3B Instruct | asu-rc/qwen3-30b-a3b-instruct-2507 | Qwen3 | 30 | 3 |  | qwen3-30b-a3b-instruct-2507@vllm-0.26.0-f562c4cb | api-40c4f55acb581b43 | 2026-12-15T15:59:21+00:00 |
| 4 | Qwen3 30B-A3B Thinking | asu-rc/qwen3-30b-a3b-thinking-2507 | Qwen3 | 30 | 3 |  | qwen3-30b-a3b-thinking-2507@vllm-0.26.0-a6798255 | api-40c4f55acb581b43 | 2026-12-15T15:59:21+00:00 |
| 4 | Qwen3 235B-A22B Instruct | asu-rc/qwen3-235b-a22b-instruct-2507 | Qwen3 | 235 | 22 |  | qwen3-235b-a22b-instruct-2507@vllm-0.26.0-tp4-c6bead50 | api-40c4f55acb581b43 | 2026-12-15T15:59:21+00:00 |
| 4 | Qwen3 235B-A22B Thinking | asu-rc/qwen3-235b-a22b-thinking-2507 | Qwen3 | 235 | 22 |  | qwen3-235b-a22b-thinking-2507@vllm-0.26.0-tp4-f917f154 | api-40c4f55acb581b43 | 2026-12-15T15:59:21+00:00 |
| 4 | Inkling 2 Mini | asu-rc/inkling2-mini | Inkling 2 | 26 | 3.4 | bf16 | inkling2-mini@vllm-0.28.1rc1.dev944+gced6857af-tp4-c06802ab | api-960fdf0a8f48ce8c | 2026-12-15T15:59:20+00:00 |
| 4 | Inkling 2 Small | asu-rc/inkling2-small | Inkling 2 | 594 | 17 | nvfp4 | inkling2-small@vllm-0.28.1rc1.dev944+gced6857af-tp8-ccd2e708 | api-960fdf0a8f48ce8c | 2026-12-15T15:59:20+00:00 |
| 4 | Qwen4 35B-A3B | asu-rc/qwen4-35b-a3b | Qwen4 | 35 | 3 | bf16 | qwen4-35b-a3b@vllm-0.28.1rc1.dev944+gced6857af-tp2-ep-662ad9d9 | api-2bef010c1e74ec28 | 2026-12-15T15:59:21+00:00 |
