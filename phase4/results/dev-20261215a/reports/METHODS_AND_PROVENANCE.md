# Methods and provenance — `dev-20261215a`

> **Run** `dev-20261215a` · **stage** DEVELOPMENT · **status** COMPLETE
>
> **Confirmatory evidence is possible only in a held-out run after the development analysis is frozen. These results are not confirmatory.**

## Configuration

```json
{
 "allow_exploratory": false,
 "allow_non_a100": false,
 "analysis": {
  "B": 2000,
  "alpha": 0.05,
  "ece_bins": 10,
  "min_clusters": 8,
  "precision_at_k": [
   10,
   50
  ],
  "unit": "template"
 },
 "arm_a": {
  "conditions": [
   "rule",
   "norule",
   "norule_lenmatched"
  ],
  "program_nll": true
 },
 "armb": {
  "do_sample": false,
  "max_new_tokens": 192,
  "n_demos": 4,
  "num_beams": 1,
  "template_limit": 0
 },
 "chunk_size": 64,
 "dtype": "bfloat16",
 "families": [
  "dom",
  "blk"
 ],
 "freeze_path": null,
 "h5": {
  "budget": 3,
  "low_risk_tolerance": 0.02
 },
 "lexicons": [
  "d25s3",
  "d50s3",
  "d75s1a",
  "d75s2a",
  "d75s3a"
 ],
 "lm_head_fp32": true,
 "models": [
  "asu-rc/glm-5-2",
  "asu-rc/glm-5-3-flash",
  "asu-rc/hy4-flash",
  "asu-rc/mimo-v2-6-flash",
  "asu-rc/llama4-scout-17b",
  "asu-rc/inkling2-small",
  "asu-rc/inkling2-mini",
  "asu-rc/qwen3-235b-a22b-instruct-2507",
  "asu-rc/qwen3-235b-a22b-thinking-2507",
  "asu-rc/qwen3-30b-a3b-instruct-2507",
  "asu-rc/qwen3-30b-a3b-thinking-2507",
  "asu-rc/qwen4-35b-a3b"
 ],
 "note": "Phase 4's third development run (exploratory; the preregistration is a draft): twelve models served by the ASU RC API, chosen to add comparisons rather than rows (list and probe of 2026-12-15): a smaller model of a lab already scored (Hy4-Flash beside Hy4, MiMo-V2.6-Flash beside MiMo-V2.6-Pro, Llama 4 Scout beside Maverick, GLM-5.3-Flash beside GLM-5.2, which answered where GLM-5.3 did not); both sizes of two labs (Inkling 2 Mini and Small; Qwen3 30B-A3B and 235B-A22B); the instruct and thinking members of the same Qwen3 weights; and the newest Qwen (Qwen4 35B-A3B). Exactly the cells of Phase 3.3's held-out run and of dev-20261023a and dev-20261210a (both grammar families x its five held-out lexicons, every site), with the same settings and seeds. H4 and H5 need base twins, which served models do not have.",
 "primary": {
  "ladder": [
   0,
   1,
   2,
   4,
   8,
   16,
   32
  ],
  "paraphrases": [
   "p0",
   "p1",
   "p2"
  ],
  "site_limit": 400
 },
 "run_id": "dev-20261215a",
 "schema_version": "p4/1",
 "seeds": {
  "bootstrap": 20261002,
  "demo_order": 20261005,
  "h5_random": [
   1,
   2,
   3,
   4,
   5
  ],
  "power": 20261006
 },
 "site_limit": 0,
 "stage": "dev"
}
```

**Config hash:** `4da082c57a39680963ac23fa74f3c02fcc126b172b6925fb9952242b6459e92c`

## Scoring

One canonical scorer (`phase3_2.margins.TokenScorer`): both candidates are tokenised in full with the prefix, the longest common TOKEN prefix `k` is found, and log-probabilities are summed from `k` on both sides, so a candidate that BPE merges into the previous token is still measured (P32-001). Zero-length spans, identical tokenisations and `k = 0` raise and become excluded rows — never a silent 0.0 (P33-001). Output projection in float32 from the final hidden state: **True** (P33-002; bf16 logits quantise near-zero margins, and the sign of the margin is the outcome).

## Prompts

Rendered per lexicon from the φ-map (P33-006) and verified against every site: `rule` (28-role table), `norule` (role list, spellings withheld), `norule_lenmatched` (no-rule padded with content-free lines to the rule prompt's token count, per tokenizer), paraphrases `p0/p1/p2`. Hashes per (lexicon, condition) are in the job manifests.

## Demonstrations

Leakage-free (P33-008): never the site's template, never its program, never a prefix that replays the decision beyond the family's fixed opening. Seeded order per (family, lexicon); every ladder row stores demo ids, order hash and set hash.

## Jobs

| experiment | status | job | node | git | dirty | device | torch | cuda | transformers | models |
|---|---|---|---|---|---|---|---|---|---|---|
| arm_a | COMPLETE | local | mesquite-Alienware-m15-R7 | ce07a7d90a | True | NVIDIA GeForce RTX 3080 Ti Laptop GPU | 2.14.0+cu130 | 13.0 | 5.16.1 | mimo-v2-6-flash@mimo-v2-6- |
| arm_a | INTERRUPTED | local | mesquite-Alienware-m15-R7 | ce07a7d90a | True | NVIDIA GeForce RTX 3080 Ti Laptop GPU | 2.14.0+cu130 | 13.0 | 5.16.1 | hy4-flash@hy4-flash@ |
| arm_a | COMPLETE | local | mesquite-Alienware-m15-R7 | ce07a7d90a | True | NVIDIA GeForce RTX 3080 Ti Laptop GPU | 2.14.0+cu130 | 13.0 | 5.16.1 | inkling2-mini@inkling2-m |
| arm_a | COMPLETE | local | mesquite-Alienware-m15-R7 | ce07a7d90a | True | NVIDIA GeForce RTX 3080 Ti Laptop GPU | 2.14.0+cu130 | 13.0 | 5.16.1 | glm-5-3-flash@glm-5-3-fl |
| arm_a | COMPLETE | local | mesquite-Alienware-m15-R7 | ce07a7d90a | True | NVIDIA GeForce RTX 3080 Ti Laptop GPU | 2.14.0+cu130 | 13.0 | 5.16.1 | qwen4-35b-a3b@qwen4-35b- |
| arm_a | COMPLETE | local | mesquite-Alienware-m15-R7 | ce07a7d90a | True | NVIDIA GeForce RTX 3080 Ti Laptop GPU | 2.14.0+cu130 | 13.0 | 5.16.1 | qwen3-30b-a3b-instruct-2507@qwen3-30b- |
| arm_a | COMPLETE | local | mesquite-Alienware-m15-R7 | ce07a7d90a | True | NVIDIA GeForce RTX 3080 Ti Laptop GPU | 2.14.0+cu130 | 13.0 | 5.16.1 | llama4-scout-17b@llama4-sco |
| arm_a | COMPLETE | local | mesquite-Alienware-m15-R7 | ce07a7d90a | True | NVIDIA GeForce RTX 3080 Ti Laptop GPU | 2.14.0+cu130 | 13.0 | 5.16.1 | qwen3-30b-a3b-thinking-2507@qwen3-30b- |
| arm_a | COMPLETE | local | mesquite-Alienware-m15-R7 | ce07a7d90a | True | NVIDIA GeForce RTX 3080 Ti Laptop GPU | 2.14.0+cu130 | 13.0 | 5.16.1 | qwen3-235b-a22b-thinking-2507@qwen3-235b |
| arm_a | COMPLETE | local | mesquite-Alienware-m15-R7 | ce07a7d90a | True | NVIDIA GeForce RTX 3080 Ti Laptop GPU | 2.14.0+cu130 | 13.0 | 5.16.1 | inkling2-small@inkling2-s |
| arm_a | COMPLETE | local | mesquite-Alienware-m15-R7 | ce07a7d90a | True | NVIDIA GeForce RTX 3080 Ti Laptop GPU | 2.14.0+cu130 | 13.0 | 5.16.1 | glm-5-2@glm-5-2-mx |
| arm_a | COMPLETE | local | mesquite-Alienware-m15-R7 | ce07a7d90a | True | NVIDIA GeForce RTX 3080 Ti Laptop GPU | 2.14.0+cu130 | 13.0 | 5.16.1 | qwen3-235b-a22b-instruct-2507@qwen3-235b |
| arm_a | COMPLETE | local | mesquite-Alienware-m15-R7 | ce07a7d90a | True | NVIDIA GeForce RTX 3080 Ti Laptop GPU | 2.14.0+cu130 | 13.0 | 5.16.1 | hy4-flash@hy4-flash@ |
| armb | COMPLETE | local | mesquite-Alienware-m15-R7 | ce07a7d90a | True | NVIDIA GeForce RTX 3080 Ti Laptop GPU | 2.14.0+cu130 | 13.0 | 5.16.1 | llama4-scout-17b@llama4-sco |
| armb | COMPLETE | local | mesquite-Alienware-m15-R7 | ce07a7d90a | True | NVIDIA GeForce RTX 3080 Ti Laptop GPU | 2.14.0+cu130 | 13.0 | 5.16.1 | qwen3-30b-a3b-instruct-2507@qwen3-30b- |
| armb | COMPLETE | local | mesquite-Alienware-m15-R7 | ce07a7d90a | True | NVIDIA GeForce RTX 3080 Ti Laptop GPU | 2.14.0+cu130 | 13.0 | 5.16.1 | qwen3-30b-a3b-thinking-2507@qwen3-30b- |
| armb | COMPLETE | local | mesquite-Alienware-m15-R7 | ce07a7d90a | True | NVIDIA GeForce RTX 3080 Ti Laptop GPU | 2.14.0+cu130 | 13.0 | 5.16.1 | inkling2-mini@inkling2-m |
| armb | COMPLETE | local | mesquite-Alienware-m15-R7 | ce07a7d90a | True | NVIDIA GeForce RTX 3080 Ti Laptop GPU | 2.14.0+cu130 | 13.0 | 5.16.1 | qwen4-35b-a3b@qwen4-35b- |
| armb | COMPLETE | local | mesquite-Alienware-m15-R7 | ce07a7d90a | True | NVIDIA GeForce RTX 3080 Ti Laptop GPU | 2.14.0+cu130 | 13.0 | 5.16.1 | qwen3-235b-a22b-thinking-2507@qwen3-235b |
| armb | COMPLETE | local | mesquite-Alienware-m15-R7 | ce07a7d90a | True | NVIDIA GeForce RTX 3080 Ti Laptop GPU | 2.14.0+cu130 | 13.0 | 5.16.1 | mimo-v2-6-flash@mimo-v2-6- |
| armb | COMPLETE | local | mesquite-Alienware-m15-R7 | ce07a7d90a | True | NVIDIA GeForce RTX 3080 Ti Laptop GPU | 2.14.0+cu130 | 13.0 | 5.16.1 | glm-5-2@glm-5-2-mx |
| armb | COMPLETE | local | mesquite-Alienware-m15-R7 | ce07a7d90a | True | NVIDIA GeForce RTX 3080 Ti Laptop GPU | 2.14.0+cu130 | 13.0 | 5.16.1 | qwen3-235b-a22b-instruct-2507@qwen3-235b |
| armb | COMPLETE | local | mesquite-Alienware-m15-R7 | ce07a7d90a | True | NVIDIA GeForce RTX 3080 Ti Laptop GPU | 2.14.0+cu130 | 13.0 | 5.16.1 | glm-5-3-flash@glm-5-3-fl |
| armb | COMPLETE | local | mesquite-Alienware-m15-R7 | ce07a7d90a | True | NVIDIA GeForce RTX 3080 Ti Laptop GPU | 2.14.0+cu130 | 13.0 | 5.16.1 | inkling2-small@inkling2-s |
| armb | COMPLETE | local | mesquite-Alienware-m15-R7 | ce07a7d90a | True | NVIDIA GeForce RTX 3080 Ti Laptop GPU | 2.14.0+cu130 | 13.0 | 5.16.1 | hy4-flash@hy4-flash@ |
| primary | COMPLETE | local | mesquite-Alienware-m15-R7 | ce07a7d90a | True | NVIDIA GeForce RTX 3080 Ti Laptop GPU | 2.14.0+cu130 | 13.0 | 5.16.1 | llama4-scout-17b@llama4-sco |
| primary | COMPLETE | local | mesquite-Alienware-m15-R7 | ce07a7d90a | True | NVIDIA GeForce RTX 3080 Ti Laptop GPU | 2.14.0+cu130 | 13.0 | 5.16.1 | qwen3-30b-a3b-instruct-2507@qwen3-30b- |
| primary | COMPLETE | local | mesquite-Alienware-m15-R7 | ce07a7d90a | True | NVIDIA GeForce RTX 3080 Ti Laptop GPU | 2.14.0+cu130 | 13.0 | 5.16.1 | qwen3-30b-a3b-thinking-2507@qwen3-30b- |
| primary | COMPLETE | local | mesquite-Alienware-m15-R7 | ce07a7d90a | True | NVIDIA GeForce RTX 3080 Ti Laptop GPU | 2.14.0+cu130 | 13.0 | 5.16.1 | inkling2-mini@inkling2-m |
| primary | COMPLETE | local | mesquite-Alienware-m15-R7 | ce07a7d90a | True | NVIDIA GeForce RTX 3080 Ti Laptop GPU | 2.14.0+cu130 | 13.0 | 5.16.1 | qwen3-235b-a22b-thinking-2507@qwen3-235b |
| primary | PARTIAL | local | mesquite-Alienware-m15-R7 | ce07a7d90a | True | NVIDIA GeForce RTX 3080 Ti Laptop GPU | 2.14.0+cu130 | 13.0 | 5.16.1 | qwen4-35b-a3b@qwen4-35b- |
| primary | PARTIAL | local | mesquite-Alienware-m15-R7 | ce07a7d90a | True | NVIDIA GeForce RTX 3080 Ti Laptop GPU | 2.14.0+cu130 | 13.0 | 5.16.1 | mimo-v2-6-flash@mimo-v2-6- |
| primary | COMPLETE | local | mesquite-Alienware-m15-R7 | ce07a7d90a | True | NVIDIA GeForce RTX 3080 Ti Laptop GPU | 2.14.0+cu130 | 13.0 | 5.16.1 | qwen4-35b-a3b@qwen4-35b- |
| primary | COMPLETE | local | mesquite-Alienware-m15-R7 | ce07a7d90a | True | NVIDIA GeForce RTX 3080 Ti Laptop GPU | 2.14.0+cu130 | 13.0 | 5.16.1 | qwen3-235b-a22b-instruct-2507@qwen3-235b |
| primary | COMPLETE | local | mesquite-Alienware-m15-R7 | ce07a7d90a | True | NVIDIA GeForce RTX 3080 Ti Laptop GPU | 2.14.0+cu130 | 13.0 | 5.16.1 | glm-5-2@glm-5-2-mx |
| primary | PARTIAL | local | mesquite-Alienware-m15-R7 | ce07a7d90a | True | NVIDIA GeForce RTX 3080 Ti Laptop GPU | 2.14.0+cu130 | 13.0 | 5.16.1 | mimo-v2-6-flash@mimo-v2-6- |
| primary | COMPLETE | local | mesquite-Alienware-m15-R7 | ce07a7d90a | True | NVIDIA GeForce RTX 3080 Ti Laptop GPU | 2.14.0+cu130 | 13.0 | 5.16.1 | glm-5-3-flash@glm-5-3-fl |
| primary | COMPLETE | local | mesquite-Alienware-m15-R7 | ce07a7d90a | True | NVIDIA GeForce RTX 3080 Ti Laptop GPU | 2.14.0+cu130 | 13.0 | 5.16.1 | inkling2-small@inkling2-s |
| primary | COMPLETE | local | mesquite-Alienware-m15-R7 | ce07a7d90a | True | NVIDIA GeForce RTX 3080 Ti Laptop GPU | 2.14.0+cu130 | 13.0 | 5.16.1 | hy4-flash@hy4-flash@ |
| primary | COMPLETE | local | mesquite-Alienware-m15-R7 | ce07a7d90a | True | NVIDIA GeForce RTX 3080 Ti Laptop GPU | 2.14.0+cu130 | 13.0 | 5.16.1 | mimo-v2-6-flash@mimo-v2-6- |

## Materials hashes

```json
{
 "blk_grammar": "3070a10af2f960c018b72dfbdf4525d42cb2d35e3ce0693c3d17c0535baea4f3",
 "phi_d25s3.json": "e62d20283c725b6682b80bae60b5ca4f4c85e7fc7a669a33c62aef4d5bf149b7",
 "phi_d50s3.json": "68baa8b14c9c474b90f5d57050d7f58c5ecb4e189a87510afff5a204fbd6975d",
 "phi_d75s1a.json": "0c791fb9aab85bfc9a7b8b319a7b5a7560269bc9fd8c560e390424d69b7d3e45",
 "phi_d75s2a.json": "f798b2eea25b01b76e803e37304a7049f0b1e250893028c71ea4450a173cea18",
 "phi_d75s3a.json": "f7b2e82e4bd9bf375aca1b34762e1393e4cde5678bd7019800a2828b7a186ff4",
 "templates": "482a72a7b0e27b2b29e8a6af3001ccaedb2ef8457c2e24b23172cabc84dc8e78",
 "terminals.json": "89a25a4ff6d28295e2002728696b88070908075eb592e7017ea0012499d50db5"
}
```

57 source files hashed (see any job manifest).
