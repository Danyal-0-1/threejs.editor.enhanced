# Provenance (dev-20261023a, dev-20261210a, dev-20261215a)

- made: 2026-12-16T17:43:56+00:00
- script: `phase4/code/tools/paper_figures_api.py` (sha256 1f0d6d969a3e644f…)
- Phase 4 run: `dev-20261023a`; config hash c786cd79962f
- Phase 4 run: `dev-20261210a`; config hash 56285906b8ca
- Phase 4 run: `dev-20261215a`; config hash 4da082c57a39
- Kaplan-Meier medians and intervals corrected by deviation D14 (analysis_addenda/km_median_d14/) for: heldout-20261007a, dev-20261023a
- Phase 3.3 run: `/home/mesquite/Desktop/projects/Lab/threejs.editor/threejs.editor.enhanced/phase3_3/sol_results/heldout-20261007a` (instruct models only)
- bootstrap: B = 2000, seed 20261002, template clusters, Phase 3.3's streams (`<grammar>/reversion/instruct`, `<grammar>/figure/arm_b`)

## Checks (each one refuses on a mismatch)

- left out on request (--exclude): asu-rc/glm-5-3
- every served model in the ladder scored Phase 3.3's ladder sites at every rung (400 sites over both grammars)
- left out of the ladder only (--exclude-ladder): asu-rc/muse-spark-open (its deployment returned no log-probabilities for the first 1,024 tokens of any longer prompt, so the ladder's prompts (up to 32 worked examples) could not be scored)
- both runs scored the same 1515 dom and 1515 blk sites, on 80 and 80 templates and the lexicons d25s3, d50s3, d75s1a, d75s2a, d75s3a
- Phase 3.3: the per-lexicon mean rule effect equals the export in all 200 model x grammar x lexicon x control cells, and the reversion counts and rates in all 400 model x grammar x lexicon x role cells
- Phase 4: the per-lexicon mean rule effect equals the export in all 620 model x grammar x lexicon x control cells, and the reversion counts and rates in all 1240 model x grammar x lexicon x role cells
- figure 'scale': 11 family lines drawn (Qwen2.5-Coder 0.5B Instruct → Qwen2.5-Coder 1.5B Instruct → Qwen2.5-Coder 3B Instruct → Qwen2.5-Coder 7B Instruct → Qwen2.5-Coder 14B Instruct → Qwen2.5-Coder 32B Instruct; DeepSeek-Coder 1.3B Instruct → DeepSeek-Coder 33B Instruct; OLMo 3 7B Instruct → OLMo 3 32B Instruct; Qwen3.5 27B → Qwen3.5 122B-A10B → Qwen3.5 397B-A17B; Llama 4 Scout → Llama 4 Maverick; GLM-5.3-Flash → GLM-5.2; MiMo-V2.6-Flash → MiMo-V2.6-Pro; Hy4-Flash → Hy4; Qwen3 30B-A3B Instruct → Qwen3 235B-A22B Instruct; Qwen3 30B-A3B Thinking → Qwen3 235B-A22B Thinking; Inkling 2 Mini → Inkling 2 Small)
- Kaplan-Meier medians recomputed EXACTLY from the site rows equal each run's median in all 80 model x grammar groups (as exported, or as corrected by D14 for heldout-20261007a, dev-20261023a)
- Arm B site, reach, reversion, correct-program and parse-failure counts equal each run's hurdle table for all 82 model x grammar groups
- every one of the 9300 re-scored sites' 'run' margins is the run's exported margin
- pairs: 14 drawn from one lab or one set of weights; 3 of 28 pair x grammar changes have an interval that excludes zero
- LaTeX tables written: tabF1_reversion, tabF2_rule_effect, tabF3_adaptation, tab3_adaptation, tabF4_generation, tabG1_served_checks, tab5_pairs, tabE1_all_models, tab1_models, tab2_h4 (none names the inference service)

## Inputs (sha256)

- Phase 3.3 heldout-20261007a: km_median_d14/km_medians_d14.csv: `4ab189a5e8e586605cacb45bc4d86f8ec42cf676561120125f20c682dbdaf2e7`
- Phase 3.3: csv/arm_a_long.csv: `2d1ef380b2384dee5076441ecf712093ceed08064dd5e4df0b54269d694f56f2`
- Phase 3.3: csv/arm_b_generations.csv: `ad697518d561db0651fd709517d38f422de1e7efda5accd0d44d42bb37ac01ec`
- Phase 3.3: csv/arm_b_hurdle.csv: `f4848325cf551c9a845960b9733a5476226feac373b75f9b63c219b4182d7a51`
- Phase 3.3: csv/extinction_rung_long.csv: `b45135cd3e66618c0946019eb3a02d1df3956379b67a809f92278040641f2745`
- Phase 3.3: csv/kstar_survival.csv: `f40d35775c8779adadd77757eeb4b598116d92c577739137980656dd3f63fe0d`
- Phase 3.3: csv/rule_effect.csv: `76311f8e45875bf0c414aafd365e6e79cfcce8d2fcc8b70b7e9e9e53f668c9d1`
- Phase 3.3: exploratory/cross_family_h4_summary.csv: `0f9768eb5e3c80d8360bbfa62cb5581fc1789cc29e03dc8c8b9fd589b74d04f1`
- Phase 3.3: paper_figures/tables/T2_h4.csv: `4a7a1fb579e0f20015166291a1546476c2607cfa6ab95c92adadf333d4ac56e9`
- Phase 4 dev-20261023a: analysis_addenda/retest/retest_2026-10-24.csv: `40282406944adc4c8c41aeea3f433cf1452cb58fb21c16a44d8bcf6c70cace34`
- Phase 4 dev-20261023a: csv/arm_a_long.csv: `cd48f20f76b2f56dc002f4096b97f334613f9654fd18c55153ad0dc2e068ff7e`
- Phase 4 dev-20261023a: csv/arm_b_generations.csv: `6908ff62592464760bc0360e216d38fd181cde130a5a8c77cc06d974845559c6`
- Phase 4 dev-20261023a: csv/arm_b_hurdle.csv: `e28219ec27ee84d880dcd903200316f6ccc75153b4d8a0ba5c32c5fa08ce236a`
- Phase 4 dev-20261023a: csv/extinction_rung_long.csv: `73ff942898206b8f9250c8d7a09639628df5bbe7b9cc8f95e719a31fda4de7c7`
- Phase 4 dev-20261023a: csv/kstar_survival.csv: `68bb4e863da5d353d0c7e5fa0c76d6b99a9eaaa95d044a86378d72f9bc623db3`
- Phase 4 dev-20261023a: csv/rule_effect.csv: `88aa3bfd7daeff5dab9b4c6d51e6c50889927cf89c42e685cf6b17e3706178df`
- Phase 4 dev-20261023a: km_median_d14/km_medians_d14.csv: `330f254e31ab54ae524370ee9c1c73d58a3290f40865b0860b0518498d265a4c`
- Phase 4 dev-20261210a: analysis_addenda/retest/retest_2026-12-11.csv: `d38b3fb699272c72e9f3d20d1f22c18d311450d8cee02e39a2049c08b2d1da3a`
- Phase 4 dev-20261210a: csv/arm_a_long.csv: `8281567ff88971697b585bc16b64c99a113f5539a7c242f3b450af58e6c62bda`
- Phase 4 dev-20261210a: csv/arm_b_generations.csv: `1500478f959505fe8fb33a7604ea2503e565ed9c61b8835e3fe0ed262da57b05`
- Phase 4 dev-20261210a: csv/arm_b_hurdle.csv: `d53204822fa31570c7d4163ece42e18e9983f86c11e2d188d66d14c112c1fc85`
- Phase 4 dev-20261210a: csv/extinction_rung_long.csv: `d6e70249e9b8133e8645569198b41ae2085154fed1ed4ae1295c032a1226a111`
- Phase 4 dev-20261210a: csv/kstar_survival.csv: `d55042a7dc7be483fa263e173a7b6c7aab350b9870f04c5a7b61d37d50da087d`
- Phase 4 dev-20261210a: csv/rule_effect.csv: `474f4d52a09da5a7e4404c15fa4ed03e17af247af017ae2535a4127df37e31f1`
- Phase 4 dev-20261215a: analysis_addenda/retest/retest_2026-12-16.csv: `5d48418ef29c6eb41f985972f59e46f2ddf1781e0c106d0bf1ef3f62cfa29d92`
- Phase 4 dev-20261215a: csv/arm_a_long.csv: `e77ea53f2ab360f131f425b6c7b83c6e228e94b892d560793e4e699e789cf660`
- Phase 4 dev-20261215a: csv/arm_b_generations.csv: `ac5c419e82f6a8127d358c6d4249612064f838ea446077f1f5ac36a1ff933cb3`
- Phase 4 dev-20261215a: csv/arm_b_hurdle.csv: `858908c84295c62efaee65c8c5077991cc99189818931a4cab2ca0e0de5fee34`
- Phase 4 dev-20261215a: csv/extinction_rung_long.csv: `b3dfda9a090d31a3b06a5eb54782634821036f05b6e6bca95d257aa74ab2d19d`
- Phase 4 dev-20261215a: csv/kstar_survival.csv: `fbe97d83f0f5b2e4720d18f0aa25534abb9e6ae82d999eaddfb45992445e184d`
- Phase 4 dev-20261215a: csv/rule_effect.csv: `909724018f397fd15fa88c2489548eea104dcf1f9f07cce183de2d16ab6bf77b`
