# Related work: the December 2026 scan

> Written 2026-12-10, for the ACL 2027 submission (ARR deadline 4 January 2027). It extends
> [`litreture_reveiw_1.md`](litreture_reveiw_1.md), whose search stopped in September–October 2026.
> Every entry below was checked on its official page (ACL Anthology or arXiv) on 2026-12-10; the
> BibTeX keys are in the paper's `bib/references.bib`.

## How it was done

Web searches on 2026-12-10 for work since September 2026, and for anything the first review
missed, on:

- redefined or swapped keywords and identifiers in code generation; counterfactual programming tasks;
- in-context rules against pretrained priors (semantic override, semantic inertia), and how scale changes it;
- whether an instruct model's errors are predicted by its base model;
- LLMs writing DSLs whose vocabulary is defined in the prompt, or which change their keywords.

This was a scan, not a systematic review: about ten queries, with every hit checked by title and
abstract. Before submitting, repeat it in the last week of December (ARR treats papers that appeared
less than 3 months before the deadline as contemporaneous: they need not be compared against, but
should be cited if known).

## What it found

**Nothing preempts the paper's headline** (an instruct model reverts where its own base model leans,
preregistered and tested on held-out mappings). No paper found tests base-to-instruct inheritance of
prior-driven errors, and none studies respellings that turn familiar symbols into silent collisions.

| paper | key | what it shows | how close | where it belongs |
|---|---|---|---|---|
| Wu et al., *Reasoning or Reciting?*, NAACL 2024 | `wu-etal-2024-reasoning` | performance drops on counterfactual variants of tasks, including programming with changed conventions | **close**: already named as one of the two closest papers ([09 §6](../phase3_3/heldout_results_explained/09_conclusions_claim_strength_and_venues.md)); was missing from the .bib | Related work, paragraph 1, and the introduction's contrast |
| Wei et al., *Larger Language Models Do In-Context Learning Differently*, arXiv 2023 | `wei2023larger` | larger models can override semantic priors with flipped in-context labels | medium: the ICL-against-priors background; it suggests scale *helps*, which our reversion results do not show | Related work, paragraph 3; the scale discussion |
| Xu et al., *Code over Words: Overcoming Semantic Inertia via Code-Grounded Reasoning*, Findings of ACL 2026 | `xu-etal-2026-code-words` | models keep pretrained associations when in-context rules contradict them (a rule game); with natural-language prompts this gets *worse* with scale (Llama-3 70B vs 8B), and code grounding restores scaling | **medium-high for the "scale does not cure it" claim**: an independent case of prior reliance that does not fall with size. Not a DSL, no base/instruct inheritance, no preregistration | Related work, paragraphs 2–3; cite next to our scale result as converging evidence |
| Bannihatti Kumar et al., *Syntax Without Semantics: Teaching LLMs to Code in an Unseen Language*, arXiv 2026 (accepted at COLM 2026) | `kumar2026syntax` | in PyLang, a language no model has seen, fine-tuning fixes syntax but leaves an "implementation fidelity gap" | low-medium: an *unseen* language, where our respellings reuse *familiar* symbols; the opposite failure (unknown syntax vs. familiar syntax that wins) | Related work, paragraph 4 (generating unfamiliar languages); a useful contrast for the design guidance |
| Zhang et al., *Leveraging LLMs to Support Co-Evolution between Definitions and Instances of Textual DSLs*, arXiv 2026 | `zhang2026coevolution` | LLMs updating DSL instances after grammar changes, mostly keyword renamings | low: DSL keyword renaming as a practical setting; no collision analysis | Introduction (why redefined DSLs matter) or paragraph 4 |

Also seen and judged **not** needed: *The Instruction Tax on Factual Recall* (arXiv 2610.28407; base
models beating their instruct twins on factual recall, not error inheritance), *Instruction-Tuned
Language Models Cannot Sample from Distributions They Can Describe* (arXiv 2607.25292), and
*Contextualized Code Pretraining for Code Generation* (arXiv 2605.17957). Their abstracts were read;
none tests what this paper tests.

## What to do with it in the paper

1. Cite Wu et al. (2024) beside Miceli-Barone et al. (2023) as the two closest papers, and state the
   difference in one sentence: a preregistered held-out test, site-level prediction from the base
   model, adaptation curves with censoring, and repair.
2. Cite *Code over Words* in the scale result: prior reliance that does not fall with size is now
   seen in two settings.
3. Use *Syntax Without Semantics* to sharpen the design guidance: an unfamiliar alphabet removes
   silent collisions, but a wholly unseen language has its own cost (the fidelity gap).

Sources: [Wu et al. 2024](https://aclanthology.org/2024.naacl-long.102/) ·
[Xu et al. 2026](https://aclanthology.org/2026.findings-acl.819/) ·
[Wei et al. 2023](https://arxiv.org/abs/2303.03846) ·
[Bannihatti Kumar et al. 2026](https://arxiv.org/abs/2605.15607) ·
[Zhang et al. 2026](https://arxiv.org/abs/2602.11904) ·
[The Instruction Tax on Factual Recall](https://arxiv.org/pdf/2610.28407) ·
[Instruction-Tuned LMs Cannot Sample…](https://arxiv.org/html/2607.25292v1) ·
[Contextualized Code Pretraining](https://arxiv.org/abs/2605.17957)
