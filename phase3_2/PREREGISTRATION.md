# PREREGISTRATION — Phase 3.3 confirmatory run

**Frozen:** 2026-10-02, before any Sol run and before any checkpoint above 3B
has been scored. Everything below is fixed in advance. Deviations go in a
"Deviations" section appended at the end, never by editing the text above it.

Next-steps item 7. Nothing here may be revised after a held-out cell is seen.

---

## 1. Hypotheses

**H4 (confirmatory, primary scientific claim).** A base checkpoint's
preference between the two competing spellings at an exact decision site
predicts which sites an instruction checkpoint gets wrong, on **held-out
mappings and a held-out grammar family**.

**Primary endpoint:** the extinction threshold `k*` — the interpolated number
of in-context examples at which `M_seq` first crosses zero.

**H5 (confirmatory, applied claim).** Rewriting only predicted-high-risk
sites reduces reversion more **per changed symbol** than random or global
rewriting, with canonical-IR equality proved over the whole corpus.

**H2 (exploratory, not confirmatory).** The prior × local-context interaction.
Reported on three scales with the sign-agreement rule; **never** promoted to a
headline claim in this run.

---

## 2. Splits — frozen

| role | cells |
|---|---|
| **development** | family `dom` × lexicons {δ25s1, δ25s2, δ50s1, δ50s2} |
| **held-out mapping** | δ25s3, δ50s3, and all of δ75 (s1a, s2a, s3a) |
| **held-out grammar family** | **all of `blk`** |
| **held-out models** | everything except Qwen2.5-Coder 0.5B/1.5B |

No held-out cell may inform candidate construction, score definition,
calibration, thresholds, prompt wording, or site exclusions. Development data
may be re-used freely.

---

## 3. Success criteria — numeric, declared in advance

**H4 is supported** iff **all** hold on the held-out cells:

1. AUROC of the site-risk score exceeds `identity_baseline` by **≥ 0.10**,
   with a 95% cluster-bootstrap interval on the difference excluding 0;
2. AUROC exceeds `length_baseline` by **≥ 0.05**, interval excluding 0;
3. AUROC ≥ **0.65** in absolute terms on the held-out **grammar family**;
4. the ranking holds in **both** families separately — never pooled.

**H4 is refuted** if any of (1)–(3) fails on held-out data, or if the score
separates lexicons but not sites within a lexicon.

**H5 is supported** iff error reduction per changed symbol exceeds the
matched-budget random-rewrite control with an interval excluding 0, **and**
reversion at low-risk control sites does not worsen by more than 0.02.

---

## 4. Analysis — frozen

- **Resampling unit:** `template` (primary) and `lexicon` (secondary, only
  once ≥ 8 lexicons are in the cell). **Never sites** — they are nested in
  templates and 36.4% share a prefix.
- **Intervals:** 95% percentile cluster bootstrap, B = 2000, seed 20261002.
  `analysis.cluster_bootstrap` returns `None` below 8 clusters and that is
  reported as "no interval", never as a point estimate alone.
- **Family:** fixed stratification factor, never a random effect (2 levels).
- **Censoring:** curves that never cross have `k_star = None` and are
  **retained** as censored. Censoring rate is reported beside every `k*`.
- **Multiplicity:** one primary (`k*` on held-out). Holm within the
  confirmatory family of H4 criteria; Benjamini–Hochberg for exploratory
  stratum and per-terminal comparisons.
- **Primary prompt:** `prompts.rule_prompt` (`p0`). `p1`/`p2` are a
  robustness check; if the three disagree in sign, the headline is the
  **range**, not the best variant.

---

## 5. Exclusions — declared before seeing data

A site is ineligible if **any** of:

1. `collision != SEMANTIC`;
2. it is not prefix-distinct after `dedupe_by_prefix`;
3. `m_seq == 0.0` exactly (degenerate tokenisation; currently 3 / 2,176);
4. its template fails to render or parse in either family.

Exclusion counts are reported. No exclusion may be added after inspecting
held-out outcomes.

---

## 6. Stopping rules

- **Stop and publish a negative result** if H4 fails criteria (1)–(3) on
  held-out data with adequate power. A released benchmark plus a
  well-powered null is a result.
- **Do not proceed to mechanism** unless a behavioural effect replicates on
  the held-out grammar family. (Unchanged behavioural gate.)
- **Do not scale beyond 3B** until the effect is present in `blk` with an
  interval excluding the null.

---

## 7. Power — stated honestly

**No power simulation has been run.** The planned Sol run is sized by what is
cheap (Arm A is forward-only), not by a power calculation. Consequence,
stated in advance: a null result from this run is **not** strong evidence of
absence, and will be reported as "underpowered for the smallest meaningful
effect" unless a simulation is completed first.

Known n: 3,326 prefix-distinct semantic sites in 80 templates and 9 lexicons.
The effective unit count is **80 templates**, not 3,326.

---

## 8. What is already known and therefore NOT confirmatory

These were measured before freezing and are **exploratory** regardless of how
they come out at scale:

- reversion ≈ 0.41–0.46 with the token table present (0.5B, `d50s1`);
- the rule effect is ≈ +0.16 to +0.22 nats, with **3 of 4 cells'
  intervals including zero**;
- `blk` ≈ `dom` on reversion;
- sigil and verb strata occupy nearly disjoint token-length signatures, so
  the 3D-knowledge contrast is **not currently identifiable**.

---

## Deviations

*(append below; do not edit anything above)*

- none yet

*(The "none yet" line above was true when the file was frozen on 2026-10-02.
Everything below was appended on 2026-10-05; nothing above "## Deviations"
has been edited — `sol/tests/test_prereg_env.py` verifies the frozen text's
SHA-256 is still a0146494a27d1206d0efc3cb7f77d2413bc09a4aedcb98a632a5c61f09f5f014.)*

### D1 — 2026-10-05 — `blk` is not a clean held-out grammar family

**What happened.** §2 lists "all of `blk`" as the held-out grammar family. But
`blk x d50s1` was scored BEFORE the freeze (Phase 3.2 balanced Arm A, 272 sites,
0.5B base + instruct; Phase 3.3 primary run, 60 sites), and §8 of this very
document reports "`blk` ≈ `dom` on reversion". The family was inspected.

**Change.** `blk` is no longer called a held-out grammar family anywhere in
code or reports. `sol/src/p33/splits.py` classifies `blk x {dev lexicon}` as
EXPLORATORY-CONTAMINATED (refused unless explicitly allowed, then labelled) and
`blk x {never-scored held-out mapping}` as HELDOUT-WEAK-FAMILY: a weaker test in
which the grammar has been seen but that mapping has not. No new grammar family
is invented; `APPROVED_NEW_FAMILIES` is empty.

**Scientific consequence.** H4 criterion 3 ("AUROC ≥ 0.65 on the held-out
grammar family") is **NOT TESTABLE** until a new grammar family is explicitly
approved, designed and frozen. H4 can therefore at most be supported on held-out
MAPPINGS and MODELS, never on a held-out grammar. The §6 gate "do not scale
beyond 3B until the effect is present in `blk`" cannot be satisfied by `blk`
evidence and is implemented as "no model above 3B in any stage".

### D2 — 2026-10-05 — Qwen2.5-Coder-3B was observed before the freeze

`arm_a_sizes.json` (Phase 3.2) scored 3B base and instruct on `dom x d50s1`
under a superseded protocol (dom only, no token table, pre-P32-002). 3B
remains a held-out model but every 3B row and aggregate is labelled
HELDOUT-WEAKENED. **Consequence:** 3B cannot be the sole basis of a held-out-model claim.

### D3 — 2026-10-05 — `k*` definition clarified; pre-freeze `k*` values withdrawn

§4 said only that curves which never cross are censored. The implementation
left already-correct sites without a `k*` (84 of 125), took a later re-crossing
for the other 41, and marked 16 crossed-then-dropped curves as censored.
Separately, 82 of the 120 pre-freeze extinction sites had their own target
program among the demonstrations. **Change:** `M(0) ≥ 0 ⇒ k* = 0`; otherwise
the first upward crossing, interpolated; no crossing ⇒ censored; a curve that
crosses and later drops is not censored; KM summaries for ALL sites and for
INITIALLY-WRONG sites; median-among-crossers retained as a labelled diagnostic
only; demonstrations exclude the target template, its program and any prefix
that replays the decision. **Consequence:** the pre-freeze `k*` ≈ 5–7 figures
(Phase 3.3 reports) are withdrawn as contaminated; they are not evidence.

### D4 — 2026-10-05 — pre-freeze rule-effect intervals withdrawn

The template-cluster bootstrap collapsed duplicate draws when pairing rule
with no-rule rows by `site_id`, so resamples were effectively drawn without
replacement (verified: a hand example returned 2.0 instead of 5/3). Fixed in
`phase3_2.analysis`. **Consequence:** the Phase 3.3 rule-effect intervals were
exploratory and are superseded; recomputed values are reported as exploratory.

### D5 — 2026-10-05 — the de-duplication unit is now (family, lexicon)

§5 exclusion 2 said "not prefix-distinct after `dedupe_by_prefix`". The global
first-occurrence implementation was CLI-order dependent (reversing the lexicon
order moved retained `d50s2` sites from 172 to 272). Sites in different
lexicons are different stimuli because the rule table differs, so
de-duplication is now WITHIN (family, lexicon), with a canonical tie-break.
**Consequence:** eligible-site counts change; every dropped site is listed in
`split_exclusion_audit.csv` with the site it duplicates.

### D6 — 2026-10-05 — the identity baseline is constant on the eligible set

Exclusion 1 keeps only SEMANTIC sites, all of which are remapped, so the §3
identity baseline is constant there and its AUROC is exactly 0.5. Nothing is
changed. **Consequence (stated, not hidden):** criterion 1 is equivalent to
"AUROC ≥ 0.60 with the difference's interval above 0". A non-preregistered
`terminal_rate` baseline (cross-fitted per-role reversion rate) is reported as
EXPLORATORY, because it is the stronger "language-identity detector".

### D7 — 2026-10-05 — measurement precision and the length-matched control

Scoring now computes the output projection in float32 from the final hidden
state (bf16 logits quantise near-zero margins; the outcome is a margin's sign),
and adds a `norule_lenmatched` control padded to the rule prompt's token count.
**Consequence:** a methods change made before any confirmatory run; both are
recorded in every job manifest.

### D8 — 2026-10-05 — development models include the matched instruct twins

§2 names "Qwen2.5-Coder 0.5B and 1.5B" as non-held-out. H4 needs both
checkpoints of a pair, so the development set is read as base AND instruct for
0.5B and 1.5B. No other model is development.

### D9 — 2026-10-07 — tied scores in AP and precision@k; power and report corrections (before the freeze)

**What happened.** The development run `dev-20261006a` (four Qwen2.5-Coder
checkpoints on A100s; 10,224 Arm A and 16,000 primary rows) was analysed with
metric code in which AP ordered tied scores by input row, precision@k broke a
tie at the k boundary by input row, every smallest-detectable-AUROC power row
used the pilot ICC whatever ICC scenario it belonged to (25 rows, 5 distinct),
the power report showed only the ICC = 0 rule-effect rows, and the run summary
counted its report files before writing them. On the development data the
constant identity baseline's AP was 0.452 or 0.492 depending on row order (its
correct value is the prevalence, 0.468) and its precision@10 was 0.4 or 0.6.

**Change.** AP is step-wise average precision with every tied score admitted
as ONE threshold, AP = sum_j (R_j − R_(j−1)) · P_j over the distinct scores.
Precision@k is the expected precision when the k boundary falls inside a tie
and the remaining places are filled uniformly from it:
P@K = (positives above + (K − a) · p / g) / K, with K = min(k, n). Both are
invariant to row order; a constant score yields the prevalence; distinct scores
give the previous values bit for bit; with no positive class AP stays undefined.
Every power scenario (template count × ICC) is computed once, with the ICC it
reports, the pilot estimate flagged, and template counts above the 80-template
corpus labelled hypothetical. The power report shows every ICC scenario and the
design effect and effective sample size behind them.

**Scientific consequence.** No registered criterion changes: C1 and C2 compare
AUROCs, and the average-rank AUROC was already tie-correct. The risk score has
852 distinct values per pair, so its AP and precision@k are unchanged; baseline
AP and precision@k values change. The rule-effect power at the pilot ICC (0.252)
is 0.251 at 80 templates, not the 0.994 that the report displayed (ICC = 0).
The registered design is NOT changed in response here; that decision belongs
to the investigator, before the freeze. All tables were re-derived from the
saved GPU measurements without re-scoring (analysis revision
`r1-2026-10-07-metric-corrections` in the run directory).

### D10 — 2026-10-07 — models above 3B, replacing the 3B gate

**What happened.** §6 registered "do not scale beyond 3B until the effect is
present in `blk`"; D1 showed that `blk` can never supply that evidence, so the
gate was implemented as "no model above 3B in any stage". The closest prior
work evaluates 14B–70B open models, and the literature disagrees on the
direction of scale effects (inverse scaling was reported for identifier swaps),
so a study capped at 3B cannot say whether its effect survives scale.

**Change.** Decided on 2026-10-07, after the development run `dev-20261006a`
and before any freeze or held-out access, for external validity and not in
response to development outcomes: the size ceiling becomes 72B. Ten held-out
MODEL checkpoints are added, each a base/instruct pair: Qwen2.5-Coder 7B, 14B
and 32B (with 0.5B, 1.5B and 3B, a six-size ladder at a fixed tokenizer and
training recipe), DeepSeek-Coder-33B (a second code family) and Qwen2.5-72B
(general model; two A100-80GB GPUs). All are scored in bf16 with the fp32
output head and never quantized. The development set and the completed
development run are unchanged; the new models are appended to the held-out
configuration. The gated Llama-3.2-1B pair stays in the design; access to it
was granted on 2026-10-07 and both checkpoints are downloaded and pinned.

**Pre-specified analysis.** Two-sided, no predicted direction: the reversion
rate and the H4 AUROC as functions of log(parameters) within the
Qwen2.5-Coder ladder, on held-out mappings, per family and never pooled
across families. Models of other families test generality, not scale.

**Scientific consequence.** H4 is tested on held-out models up to 72B with a
calibration frozen on 0.5B and 1.5B, a stronger transfer test: the criteria
are rank-based, and calibration metrics are reported knowing they may degrade.
Outside the Qwen2.5-Coder ladder, size remains confounded with everything else
that differs between checkpoints.

### D11 — 2026-10-08 — specification of the D10 scale analysis (after the freeze, before any held-out outcome was examined)

**What happened.** D10 pre-specified a two-sided scale analysis, but the
frozen pipeline (`DEV_FREEZE.json` of `dev-20261006a`, 2026-10-07) exports only
its inputs: the per-model Arm A rows and the per-pair H4 predictions. The
analysis itself was never implemented, and D10 did not state its statistic.
This was found on 2026-10-08, while the held-out chain of `heldout-20261007a`
was running and before any held-out outcome had been examined: only job
states and cell counts had been read.

**Change.** The analysis is computed by `phase3_2/sol/scripts/scale_analysis.py`
from the frozen export's CSVs, after the export and outside the frozen code.
It adds no file to the frozen source set; the analysis-source digest stays
`3c3e772c66ecf51e`.

- Ladder: Qwen2.5-Coder 0.5B, 1.5B, 3B, 7B, 14B and 32B (registry sizes); x = log10(parameters).
- Reversion: per model, the share of Arm A rows with M < 0 in the rule condition
  (status ok), base and instruct models separately.
- H4: the AUROC of the risk score per base/instruct pair.
- Data: every lexicon of the held-out run; each grammar family separately, never pooled.
- Statistic: the OLS slope across the six sizes.
- Uncertainty: 95% percentile template-cluster bootstrap within the family, with the same
  template draw for every size; B = 2000, seed 20261002.
- Tests: two-sided bootstrap p, and Holm over all six slopes.

**Scientific consequence.** The analysis follows D10 wherever D10 is explicit.
The statistic, interval and multiplicity rule are the project's registered
defaults, applied to D10's question. It was written by the assistant and is
pending the investigator's review. Any change made after held-out outcomes are
seen would be post hoc and must be labelled so. Size is not randomized: within
the ladder the tokenizer and training recipe are fixed, but other differences
between sizes remain, so a trend is an association.

**Review.** Approved by the investigator on 2026-10-08, unchanged, before any
held-out outcome was examined.

### D12 — 2026-10-09 — gaps in the frozen held-out analysis, found after the results

**What happened.** After `heldout-20261007a` was exported, three gaps in the frozen analysis
code were found.

1. **H4 calibration.** The freeze holds Platt parameters and decision thresholds only for the
   two development pairs (Qwen2.5-Coder 0.5B and 1.5B). For the eight other pairs, the export
   wrote uncalibrated probabilities (σ(risk)) labelled `DEV_FREEZE`. It then computed ECE,
   Brier and the calibration slope after refitting a calibration on the held-out rows
   themselves: in-sample, with a slope of exactly 1.
2. **H5.** The registered test (targeted − random reduction per changed symbol, with an
   interval excluding 0) was not implemented. The export reports per-arm outcomes only. Its
   per-symbol metric counts every site of a cell, repaired and control alike.
3. **D10.** The scale analysis was not in the frozen code. It was handled by D11, specified and
   approved before any held-out outcome was examined.

**Change.** No computed number or verdict changes. The reporting rules are:

- calibration is claimed only for the two frozen pairs, and the eight in-sample values are
  labelled as such;
- H5 is reported as not supported on the descriptive evidence (targeted exceeds the mean of the
  random arms in 43 of 100 cells; mean difference −0.41 reversions per changed symbol), and no
  post-hoc test is presented as confirmatory.

**Scientific consequence.** Calibration transfer is claimed only for the development pairs
(held-out ECE 0.036–0.052). H5 is not supported. Every H4 confirmatory conclusion stands,
because the registered criteria are rank-based and never use calibration.

### D13 — 2026-10-21 — post-hoc corrections of the held-out gaps (Phase 4, step 0)

**What happened.** The gaps disclosed in D12, and two further problems listed in
`sol/heldout_results_explained/08`, were corrected after the held-out outcomes were known. The
corrections were made by `phase4/scripts/fix_heldout_problems.py`, outside the frozen code, from
the run's saved data, with no model re-run. Before correcting anything, each fix reproduces the
frozen numbers it corrects with the frozen functions, and the script refuses if it cannot. The
output is in `heldout-20261007a/analysis_addenda/phase4_fixes/`.

**Change.**

1. **H4 calibration (D12 item 1).** Out-of-sample estimates for all ten pairs:
   template-grouped 5-fold cross-fitting and cross-family transfer.
   - The eight pairs without frozen parameters, cross-fitted: ECE 0.016–0.105, slopes 0.97–0.99.
   - Transfer from the other grammar family: ECE 0.026–0.137, slopes 0.75–1.33.
2. **H5's registered test (D12 item 2).** Implemented exactly as §3 states it: targeted minus
   random per changed symbol, with a 95% template-cluster interval (B = 2000), and control
   degradation ≤ 0.02, for each family separately.
   - `dom` −0.77 [−1.96, +0.40] and `blk` −0.04 [−1.19, +1.12] per changed symbol.
   - Control degradation −0.06 and −0.05 (within the tolerance).
3. **The H5 metric's mixing (D12 item 2, second sentence).** The metric was split exactly into
   repaired-site and control-site parts.
   - At the repaired sites, targeted beats random: `dom` +0.79 [+0.06, +1.53], `blk` +2.21
     [+1.39, +3.02].
   - The registered difference is negative because unrepaired sites improved more under random
     repair: `dom` −1.57, `blk` −2.25.
4. **Arm B extraction.** A same-line "Request:" continuation was cut, and the result
   re-evaluated with the frozen evaluator.
   - 63 of 7,800 generations change.
   - Task accuracy goes from 9.6% to 9.9%.
   - No site's reach or reversion changes (205 sites re-observed).
5. **H4 per role (an open item).** The AUROC within each role is 0.63–0.98, and its interval lies
   above 0.5 in all 60 pair × grammar × role groups.

**Scientific consequence.** No registered verdict changes.

- H4's criteria are rank-based and untouched. The calibration-transfer claim stays limited to
  the two frozen pairs; the cross-fitted values are a post-hoc statement about calibratability.
- **H5 is not supported by its own registered test**, in either family. That confirms the
  descriptive verdict of D12, now with the registered interval.
- The repaired-site advantage of targeting is post hoc. It is a hypothesis for a preregistered
  follow-up with a repaired-site metric, not a finding.
- The corrected Arm B accuracy is reported beside the frozen 9.6%, never instead of it.

### D14 — 2026-12-10 — the Kaplan–Meier median in exact arithmetic (after the results)

**What happened.** `kaplan_meier` (the frozen `p33/kstar.py`, and its Phase 4 copy) takes the
median as the first event at which the survival curve S ≤ 1/2, and computed S as a product of
floating-point factors. When S equals exactly 1/2 at an event, the product can come out as
0.5000000000000001, and the median moves to the next event. Found with Phase 4's first served run
(2026-10-23) and disclosed in `explanations/phase4/api_models_results_explained/08` §6.

**Change.** S is computed in exact fractions in Phase 4's copy (`phase4/code/p4/analysis/kstar.py`,
with a regression test); the frozen code is not edited. The registered medians were corrected
post hoc by `phase4/scripts/km_median_d14.py`, outside the frozen code, from the run's exported
site rows, with no model re-run. For each of the 84 groups (model × grammar × population) the
script first reproduced the exported median and its bootstrap interval with the old arithmetic and
the run's own bootstrap (all 84 reproduced exactly), then computed both in exact arithmetic. The
output is in `heldout-20261007a/analysis_addenda/km_median_d14/`.

**Effect.** In the registered `k*` endpoint (sites initially wrong), **14 of the 42 medians move**,
by 0.02 to 1.56 examples (the largest: Llama-3.2-1B, `blk`, 6.86 → 5.30), and 7 of the 42
intervals. No ALL_SITES median moves. No other number of the run changes.

**Scientific consequence.** No verdict changes: the `k*` endpoint is a descriptive estimate with
its interval. The corrected medians are the ones reported; the exported ones stay in the run's
`csv/` and are listed beside the corrected ones in the addendum. The same correction applies to
Phase 4's first served run (6 of 18 medians move;
`phase4/results/dev-20261023a/analysis_addenda/km_median_d14/`), and every later run is exported
with the exact computation.

### D15 — 2026-12-10 — H5's targeted arm re-scored with each model's own repair (registered before the re-scored outcome)

**What happened.** Found on 2026-10-28 (`explanations/research_in_depth/experiment_code.md` §11.6):
the targeted arm's repaired lexicon was named `<lexicon>__h5_targeted_0` for every model and
grammar family, so the cache kept only the last one prepared (Llama-3.2-1B-Instruct's, `dom`), and
**84 of the 100 targeted cells were scored with another model's repair**. Their labels
(`roles_changed`, `repaired_role`, `n_changed`) followed each cell's own intended roles. The random
and global arms were not affected: their role sets depend only on the lexicon and the seed. So the
registered H5 test, and D13's F2 and F4, compared a mixture of the designed comparison (16 cells)
and an unintended one (84 cells).

**Change, fixed here before any re-scored number is seen.**

1. Each repair is named by its role set (`repair_tag` in `phase4/code/p4/experiments/h5.py`), so
   two repairs share a name only if they are the same, and every scored repair has its own IR proof.
   A regression test fails under the old naming.
2. The 100 targeted cells of `heldout-20261007a` are scored again on Sol with the Phase 4 copy of
   the pipeline: the same ten instruct checkpoints at their pinned revisions, the same environment,
   sites, prompts and seeds, the targeted arm only (`h5.arms = ["targeted"]`). The arms are
   re-derived from the run's own base-model Arm A rows, so the role sets are exactly the registered
   ones.
3. **Check of the re-run.** In the 16 cells where the intended and the scored roles agreed, the
   re-scored margins must equal the registered ones (to the run's numerical precision). If they do
   not, the re-run is not used, and H5 is reported as untested-as-designed.
4. The registered test (§3, as implemented in D13 F2) is applied to the corrected targeted rows
   with the registered random rows, each family separately; D13's repaired/control split (F4) is
   recomputed the same way.
5. Both are reported: the registered result, with this defect stated, and the corrected one. The
   corrected test is post hoc in timing (the other arms' held-out outcomes are known), but its
   specification is the registered one, written here before its outcome is observed.

**Outcome.** Not yet observed. It is added below, dated, when the re-run is complete.
