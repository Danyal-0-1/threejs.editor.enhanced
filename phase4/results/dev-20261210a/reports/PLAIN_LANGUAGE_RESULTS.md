# What this run found, in plain language — `dev-20261210a`

> **Run** `dev-20261210a` · **stage** DEVELOPMENT · **status** PARTIAL
>
> **Confirmatory evidence is possible only in a held-out run after the development analysis is frozen. These results are not confirmatory.**

> ⚠️ **PARTIAL RUN** — some expected cells are missing, failed or corrupt. Every number below covers completed cells only.

**The picture.** German *Gift* means *poison*: a fluent English speaker can write a perfectly grammatical German sentence that says something else entirely. Here the model is fluent in CSS and is handed a one-page 3DOM phrasebook; we measure how often the old habit wins anyway.

**How often the habit wins.** With the full translation table in the prompt, the familiar-but-wrong spelling was preferred at **38%–55%** of decision sites across the 101 model×lexicon cells measured.

**Does handing over the table help?** Across 100 model×lexicon cells the mean effect of the table on the margin ranged -0.06 to 1.47 nats. Its interval lies above zero (the table helps) in **78 of 100**, below zero in 0, and includes zero in 22. Helping is not the same as being enough: compare the reversion rates above.

**How many examples break the habit?** For sites that start wrong, the Kaplan–Meier median number of clean worked examples is: beam-1-0/blk: 3.44573 (censored 0.10); beam-1-0/dom: 2.66458 (censored 0.11); devstral2-123b/blk: 8.4 (censored 0.18); devstral2-123b/dom: 5.68421 (censored 0.19); gpt-oss-120b/blk: NOT REACHED (censored 0.67); gpt-oss-120b/dom: NOT REACHED (censored 0.56); hy4/blk: 3.64175 (censored 0.13); hy4/dom: 1.09778 (censored 0.14); inkling-small/blk: 9.11628 (censored 0.29); inkling-small/dom: 2.90909 (censored 0.20); llama4-maverick-17b/blk: 9.44144 (censored 0.16); llama4-maverick-17b/dom: 8 (censored 0.17); mimo-v2-6-pro/blk: 6.70968 (censored 0.12); mimo-v2-6-pro/dom: 3.87498 (censored 0.13); minimax-m3/blk: 3.75011 (censored 0.12); minimax-m3/dom: 1.77698 (censored 0.08); mistral-large-4/blk: 1.99272 (censored 0.17); mistral-large-4/dom: 1.67158 (censored 0.09). 'Censored' means the habit never broke within the ladder — those sites are kept, not dropped.

**What this does not show.** Nothing here is confirmatory: these are development numbers that set the frozen analysis. The 'does 3D knowledge matter?' question is not identifiable with these materials (sigil and verb candidates occupy disjoint token lengths). H2 is NOT TESTABLE.
