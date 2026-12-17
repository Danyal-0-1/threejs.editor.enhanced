# Figure captions (dev-20261023a, dev-20261210a, dev-20261215a, with Phase 3.3's held-out run)

Each figure is in PDF, SVG and 300-dpi PNG; `ALL_FIGURES.pdf` has them all. The numbers are in `tables/`.

**Status:** Phase 4's numbers are development results (exploratory): `phase4/PREREGISTRATION.md` was a draft when the run was made. Phase 3.3's are its registered held-out results, on the same cells.

## fig_scale

**Larger models revert as often as small ones.** Share of decision sites where the familiar spelling scores higher than the correct one (M < 0) with the token table in the prompt, against total parameters (log scale), for all 41 post-trained (instruct or thinking) models: 10 local instruct checkpoints scored with an fp32 output layer (preregistered, blue circles) and 31 served models scored through an API (exploratory, vermillion squares). (a) dom, (b) blk grammar. Vertical bars: 95% template-cluster bootstrap intervals. Grey lines join the sizes of one model family (the same post-training variant). With the table: local dom 40–52%, blk 44–53%; served dom 40–51%, blk 41–52% (Table F1). Mixtures of experts are plotted at their total parameters (active parameters: Table E1). Sizes were not assigned at random, so this is an association; the served models also differ in precision and serving (Appendix G).

## fig_table_effect

**The token table lowers reversion in almost every model, but only a little.** Share of sites reverting (M < 0) without the table, with a length-matched filler of the same length, and with the token table; (a) dom, (b) blk. Thin lines: one model each (41); thick lines: the median model of each group (blue: local checkpoints, preregistered; vermillion: served models, exploratory). The table lowers reversion in 40 of 41 models for dom and 41 for blk; the median drop is 6.3 points (dom) and 7.2 (blk). A filler of the same length does not lower it, so the drop comes from the table's content. In the registered metric (the mean change in M), the table's effect is 0.17–1.06 nats for dom and 0.16–1.35 for blk, with an interval above zero in 78 of 82 model × grammar groups (Table F2).

## fig_examples

**Worked examples lower reversion steadily, but 32 do not remove it.** Share of the same 400 sites per model reverting (M < 0) with the token table and 0, 1, 2, 4, 8, 16 or 32 leak-free worked examples in the target lexicon; (a) dom, (b) blk. Thin lines: one model each (40); thick lines: the median model of each group (blue: local checkpoints, preregistered; vermillion: served models, exploratory). The median model goes from 46% to 22% (dom) and from 49% to 25% (blk). The registered endpoint, the Kaplan–Meier median number of examples until a site first switches, is in Table 3 (local checkpoints) and Table F3 (all models): local dom 1.5–4.5, blk 3.2–11.2; served dom 1.1–8.0, blk 1.9–15.3 examples, computed in exact arithmetic (deviation D14). Not measured: Muse Spark Open (its deployment returned no log-probabilities for the first 1,024 tokens of any longer prompt, so the ladder's prompts (up to 32 worked examples) could not be scored).

## fig_generation

**In free generation, models that reach a decision site mostly write the new spelling there, with large differences between models.** Greedy generation from a natural-language request, with the token table and four worked examples in the prompt; one point per model and grammar, (a) dom, (b) blk. x: share of decision sites the program reaches (the generated text equals the target up to the site, after whitespace normalization); y: share of the reached sites where the model writes the familiar spelling. Open markers: fewer than 50 sites reached, where the share is unstable. The two rates are never multiplied. Local checkpoints: reach 4104/30300 (13.5%), familiar given reached 812/4104 (19.8%); served: reach 23577/93930 (25.1%), familiar given reached 2819/23577 (12.0%) (Table F4). Not drawn (no site reached): Hy4-Flash, gpt-oss-120b. Served models whose outputs were mostly not a valid program (reasoning text written first, or an empty reply): gpt-oss-120b 100%; Hy4-Flash 100%; Hy4 96%; Inkling-Small 88%; MiniMax-M3 85%; OLMo 3 7B Instruct 72%; Mistral Large 4 71%; OLMo 3 32B Instruct 63%.

