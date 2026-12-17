# How the experiment runs

*A guide to everything around the measurements: configurations, the registered split, the freeze
and the unlock, model pins, crash-safe storage, Slurm jobs on ASU's Sol cluster, the API path for
served models, the export, the analyses after a run, and the tests. Companion to
[`experiment_code.md`](experiment_code.md) (what each measurement computes). Written 2026-10-28;
updated 2026-12-17 with the three served runs, the finishing scripts, D14 and D15, merged from the
served-model explanations now in the archive.*

The pipeline was built for one property above all: **a number in a CSV can always be traced back,
and nothing can quietly change what it means.** Every section below is one mechanism that serves
that property.

### Jump to a topic

- [The whole run in one picture](#1-the-whole-run-in-one-picture) · [configurations](#2-a-run-configuration) · [the split](#3-the-registered-split-enforced-in-code) · [freeze and unlock](#4-development-freeze-unlock-held-out)
- [models and pins](#5-models-pins-and-preflight) · [storage](#6-crash-safe-storage-shards-markers-merge) · [provenance](#7-provenance-what-every-job-records)
- [Sol](#8-running-on-sol) · [served models](#9-running-served-models-the-api-path) · [the export](#10-the-export-19-csvs-12-plots-10-reports) · [after the run](#11-after-the-run-the-scripts-outside-the-frozen-code)
- [tests](#12-the-tests) · [the real runs](#13-the-real-runs-in-numbers) · [reproducing](#14-reproducing-a-result) · [practice](#15-practice)

---

## 1. The whole run in one picture

```text
 configs/<run>.json ──► run.py <stage> init ──► results/<run_id>/manifests/run_config.json
                                    │                 (config hash; the split checked for every cell)
 run.py prefetch ──► model_pins.json (one revision per model; served: the deployment)
                                    │
 run.py <stage> preflight ──► GPU, precision, versions, space, pins, materials, split: PASS/FAIL
                                    │
 run.py <stage> run --experiment arm_a | primary | armb | h5      (one model per array task)
        │   build_plan ─► cells ─► score ─► raw/shards/<exp>/<cell>.jsonl + checkpoints/<cell>.done.json
        ▼
 run.py merge / validate ──► merged/<exp>.jsonl + .status.json (COMPLETE | PARTIAL | EMPTY)
        ▼
 run.py export ──► csv/ (19) ─► plots/ (12 × png, svg) ─► reports/ (10)
        ▼
 after-run scripts ──► analysis_addenda/  (scale, paper figures, exploratory checks, D13 fixes)

 Governance across it all:
 dev run ─► run.py dev freeze ─► DEV_FREEZE.json (read-only + .sha256)
          ─► run.py heldout init --freeze … ─► run.py heldout unlock --confirm "<phrase>"
          ─► every held-out access re-checks code, materials and pins against the freeze
```

A run lives in one folder, `results/<run_id>/`, with fixed subfolders:
`raw/shards`, `checkpoints`, `merged`, `csv`, `plots`, `reports`, `manifests`, `logs`
([`config.RUN_SUBDIRS`](../../../phase4/code/p4/runtime/config.py#L89)), plus `analysis_addenda/`
for the scripts that run after it.

---

## 2. A run configuration

[`RunConfig`](../../../phase4/code/p4/runtime/config.py#L115) holds everything that decides what is
measured:

| field | Phase 3.3 held-out value | meaning |
|---|---|---|
| `run_id`, `stage` | `heldout-20261007a`, `heldout` | the id **must** start with its stage (`dev-`, `heldout-`, `smoke-`) |
| `models` | 21 checkpoints | the order fixes the array index: task *i* scores model *i* |
| `families`, `lexicons` | `dom`, `blk`; 5 held-out lexicons | every combination is checked against the split |
| `site_limit` | 0 (every site) | Arm A's sample size |
| `chunk_size` | 64 | sites per cell |
| `dtype`, `lm_head_fp32` | `bfloat16`, true | the model body's precision; the fp32 output head |
| `seeds` | bootstrap 20261002, demo order 20261005, H5 random 1–5, power 20261006 | every random choice is seeded |
| `arm_a` | the three conditions; program NLL on | |
| `primary` | ladder 0–32, paraphrases p0–p2, 400 sites | |
| `armb` | greedy, 192 tokens, 4 examples | |
| `h5` | budget 3, tolerance 0.02 | |
| `analysis` | B = 2000, α = 0.05, unit template, ≥ 8 clusters, P@10 and P@50, 10 ECE bins | |
| `freeze_path` | the development run's `DEV_FREEZE.json` | required for a held-out run |

[`config_hash()`](../../../phase4/code/p4/runtime/config.py#L161) is the SHA-256 of every field except
`run_id` and `note`. It is stored at init ([`shards.assert_compatible`](../../../phase4/code/p4/runtime/shards.py#L246)),
written into every cell's key, and checked on every resume: a run cannot be continued under a
changed ladder, seed, lexicon list or precision.

The configs themselves are in [`phase4/code/configs/`](../../../phase4/code/configs/README.md):
`phase3_3/dev.json` and `phase3_3/heldout.json` (Phase 3.3's, kept as a record), `dev_api.json`
(Phase 4's served-model run), and the smoke configs.

---

## 3. The registered split, enforced in code

### 3.1 Classes

[`splits.classify(family, lexicon, model)`](../../../phase4/code/p4/governance/splits.py#L155) returns
one of seven kinds, each with the **label** every output row carries:

| kind | label | Phase 3.3's cells of that kind |
|---|---|---|
| `dev` | DEVELOPMENT | `dom` × {`d25s1`, `d25s2`, `d50s1`, `d50s2`} × Qwen2.5-Coder 0.5B and 1.5B, base and instruct |
| `heldout_mapping` | HELDOUT | the development models on the held-out lexicons, `dom` |
| `heldout_model` | HELDOUT | every other registered model, held-out lexicons, `dom` |
| `heldout_model_weakened` | HELDOUT-WEAKENED | Qwen2.5-Coder 3B, observed before the freeze (D2) |
| `heldout_weak_family` | HELDOUT-WEAK-FAMILY | `blk` × held-out lexicons (D1) |
| `exploratory_contaminated` | EXPLORATORY | `blk` × development lexicons; refused unless allowed |
| `forbidden` | FORBIDDEN | an unregistered family, lexicon or model, or a model above the size ceiling |

### 3.2 Access

[`check_access(stage, family, lexicon, model)`](../../../phase4/code/p4/governance/splits.py#L198)
raises `SplitViolation` unless the cell's kind is allowed for the stage: `dev` and `smoke` touch
development cells only; `heldout` touches held-out cells only, and only with a valid unlock in its
run folder. [`enforce_config`](../../../phase4/code/p4/governance/splits.py#L229) checks **every**
cell of a configuration, and it runs first in `build_plan`, in `init`, in `preflight` and in
`fertility`: a held-out site is refused before it is even listed.

### 3.3 Phase 4's split

Phase 3.3's held-out results have been read, so nothing can be held out again. In Phase 4's copy,
every Phase 3.3 family, lexicon and model is development, `HELDOUT_LEXICONS` is empty, a held-out
run is refused, a new model is classified held-out until the preregistration decides its role, and
the size ceiling is 600B (served models need no GPU). Phase 3.3's own split is kept in
`tests/phase3_3_design.py`, so the tests can check the machinery against the registered design.

---

## 4. Development, freeze, unlock, held-out

### 4.1 The freeze

`run.py dev freeze --run dev-…` calls [`freeze.build_payload`](../../../phase4/code/p4/governance/freeze.py#L48),
which refuses unless the preregistration is no longer a draft, the development Arm A is
`COMPLETE`, and the run is a dev run. It then records:

| item | what | Phase 3.3's freeze |
|---|---|---|
| `risk_score_formula` | $-M$ of the base model under `rule`; label $M_{\mathrm{instruct}}<0$ | `neg_mseq_base_rule` |
| `calibration` | Platt parameters per development pair, fitted on development rows | 0.5B: $(-0.2984, 0.9014)$; 1.5B: $(-0.2982, 2.1419)$ |
| `decision_threshold` | Youden-optimal per pair | 0.364; 0.352 |
| `prompts` | the hash of every rendered prompt for every registered lexicon, and of `prompts.py` | 45 prompts (9 lexicons × 5 conditions) |
| `exclusions` | the four exclusion rules, verbatim | |
| `analysis_config` | B, α, unit, seeds, the criteria, "never pool families" | |
| `config_hashes` | the development config and the materials (lexicons, templates, terminals, `blk` grammar) | |
| `source_hashes` | every source file whose change could change a number | 44 files |
| `git` | the commit, and whether the tree was clean | `78b2bcd`, not clean |
| `model_pins` | the revision of every model that may be scored | 21 |

[`splits.write_freeze`](../../../phase4/code/p4/governance/splits.py#L258) writes it **once**,
atomically, with a `.sha256` sidecar, and makes both read-only. A second freeze is refused.
The git record says the tree was not clean; what protects the analysis is the source hashes, which
every held-out access re-checks (§4.3).

Phase 3.3's freeze was written at **2026-10-08 06:04:47 UTC** (23:04 MST on the 7th) by Sol job
64942745, from the development run `dev-20261006a`.

### 4.2 The unlock

`run.py heldout init --config … --run heldout-… --freeze …/DEV_FREEZE.json` creates the held-out
run. `run.py heldout unlock --run … --confirm "I have finished the development analysis and will
not change it"` calls [`write_unlock`](../../../phase4/code/p4/governance/splits.py#L305), which
refuses unless the phrase is exact, the freeze is intact, and **no source file, material or model
pin has drifted** from the freeze ([`frozen_drift`](../../../phase4/code/p4/governance/splits.py#L344)).
It writes a read-only `HELDOUT_UNLOCK.json` with the freeze's SHA-256. Phase 3.3's was written at
**06:05:31 UTC**, 44 seconds after the freeze; its provenance note
(`heldout-20261007a/UNLOCK_NOTE.md`) records that the phrase was entered by the AI assistant at the
investigator's explicit direction.

### 4.3 Every held-out access

[`load_unlock`](../../../phase4/code/p4/governance/splits.py#L373), reached through `check_access`,
re-verifies the freeze's sidecar, the unlock's freeze hash and, once per process, the drift check
itself. This closes the gap of the first version, which checked the code only when unlocking
(defect P33-015): code edited after the unlock now refuses to score or analyse held-out cells.

**Say it aloud:** "The freeze is a read-only hash of every choice and every file the analysis
depends on; the unlock needs an exact phrase, and every held-out access re-checks that nothing has
moved since."

---

## 5. Models, pins and preflight

### 5.1 The registry

[`registry.py`](../../../phase4/code/p4/governance/registry.py) lists every model the programme may
touch, as `ModelSpec`: id, family, size, kind (base or instruct), its **pair**, size tier, whether
it is gated, how many A100-80GB GPUs it needs, and, for served models, the served name and
quantization. A model without a twin (StarCoder2-3B; every served model) can enter Arm A, Arm B
and fertility, but never H4 or H5.

### 5.2 Pins: `run.py prefetch`

[`prefetch.py`](../../../phase4/code/p4/runtime/prefetch.py) downloads **without instantiating**
(the old script loaded each model into memory just to download it): `snapshot_download` of an exact
commit, restricted to `allow_patterns` chosen from the repo's file list, then a size check (and,
with `--checksums`, the LFS SHA-256). It writes `model_pins.json`: per model, the revision, the
patterns, the files and the tokenizer fingerprint. An already pinned model keeps its pin unless
`--repin` (defect P33-018: re-running prefetch used to re-pin every updated model, which would have
made every held-out command refuse on drift). A served model's pin is the deployment that answers,
`"<served name>@<system fingerprint>"`. Gated models read `HF_TOKEN` from the environment; the
token is never written.

### 5.3 Preflight

[`preflight.run`](../../../phase4/code/p4/runtime/preflight.py) runs before any model is loaded and
fails the job (exit 2) on any `FAIL`:

| check | what |
|---|---|
| scheduler | the job's partition, QOS and account are the configured ones |
| gpu | `nvidia-smi` answers, CUDA is visible, the device is an A100 (waivable, and recorded) |
| precision | bf16 is supported when the run asks for it |
| versions | torch, CUDA, driver and transformers recorded (Sol's environment named *pytorch-gpu-2.3.1* reported torch 2.11.0, so names are never trusted) |
| space | free GPU memory for the task's models, free disk for results and the model cache |
| models | every model resolves **offline** to its pinned revision; served models: the answering deployment equals the pin |
| output | the run folder is writable |
| materials | the materials hashes equal those recorded at run creation |
| split | every cell is allowed for the stage |

---

## 6. Crash-safe storage: shards, markers, merge

### 6.1 Writing a cell

[`ShardStore.write`](../../../phase4/code/p4/runtime/shards.py#L132):

1. every row must have a `row_key`;
2. the rows are written as JSON lines to a temporary file made by `mkstemp` **in the target
   folder**, flushed, `fsync`ed and moved into place with `os.replace`, which is atomic: a reader
   sees the old file or the new one, never half of one ([`config.atomic_write_text`](../../../phase4/code/p4/runtime/config.py#L198));
3. then the **done-marker** `checkpoints/<exp>/<cell>.done.json`, also atomic: the cell's fields,
   its row count, the shard's SHA-256, the time, the host and the job.

A killed job can therefore lose at most the cell it was writing. Unique temporary names matter on a
cluster: Slurm array tasks start together on different nodes and can share a process id (defect
P33-014).

### 6.2 The four states of a cell

[`ShardStore.status`](../../../phase4/code/p4/runtime/shards.py#L98):

| state | when |
|---|---|
| `done` | the marker exists, the shard exists, its SHA-256 and its row count match the marker, and every line parses |
| `corrupt` | a marker without a shard, a hash or count mismatch, or an unreadable file: quarantined on the next run |
| `failed` | a `.failed.json` records the error (OOM, ERROR, INTERRUPTED) and its traceback |
| `missing` | nothing yet |

A resume re-runs everything that is not `done`.

### 6.3 Merging

[`ShardStore.merge(expected_keys)`](../../../phase4/code/p4/runtime/shards.py#L196) reads every
expected cell that is `done`, keys rows by `row_key`, drops exact duplicates (and counts them),
**refuses** conflicting duplicates, sorts, and labels the result `COMPLETE`, `PARTIAL` or `EMPTY`.
`write_merged` writes `merged/<exp>.jsonl` and a status file with the hash, byte-for-byte
deterministic. `run.py validate` merges everything and exits 3 unless all four experiments are
`COMPLETE`.

### 6.4 Exit codes

| code | meaning |
|---:|---|
| 0 | complete |
| 1 | an error |
| 2 | a refusal: preflight failed, a split violation, a freeze or unlock refused |
| 3 | partial or incomplete |
| 4 | interrupted: run the same command again to resume |

---

## 7. Provenance: what every job records

[`JobManifest`](../../../phase4/code/p4/governance/provenance.py) writes
`manifests/job_<experiment>_<job>_<task>_<pid>.json` at the **start** (status `RUNNING`) and
rewrites it at the end (`COMPLETE`, `PARTIAL`, `FAILED` or `INTERRUPTED`): the command line, the
configuration and its hash, the seeds, the git commit and cleanliness, the Slurm identity (job,
array task, node, partition, QOS, account), package versions, the GPU, the dtype and fp32 flag, the
Hugging Face environment, free disk, every source and materials hash, each model's revision and
tokenizer, and the hash of every prompt used. Every shard marker carries the job identity, so any
row can be traced to the job, node, code and weights that produced it. `job_provenance.csv`
collects them.

---

## 8. Running on Sol

### 8.1 Environment

[`sol/sol.env`](../../../phase4/code/sol/sol.env) sets every location and scheduler value from the
environment, with documented defaults and **no username**: the account, `public` partition and QOS,
one A100-80GB (`--gres=gpu:a100:1 --constraint=a100_80`), the code and results roots under
`$HOME`, and the model cache **in scratch** (`$SCRATCH/hf`). It also unsets `P4_FAKE`, so a fake
scorer left over from the tests can never score a real job. Scoring jobs run with
`HF_HUB_OFFLINE=1`: they never touch the network.

### 8.2 `submit.sh`: the only way to submit

[`sol/submit.sh <job> <run_id>`](../../../phase4/code/sol/submit.sh) creates the log folder first
(Slurm opens the log files before the job body runs), takes the resources from `sol.env`, and picks
the array indices of the models that need **this** profile's number of GPUs
(`run.py array-indices --gpus N`):

| job | resources | runs |
|---|---|---|
| `cpu_tests` | 4 CPUs, 1 h | the test suite on a CPU node |
| `prefetch` | 4 CPUs, 6 h | `run.py prefetch` |
| `smoke` | 1 GPU, 45 min | one model, one cell, every stage |
| `dev_arm_a`, `dev_primary` | 1 GPU, 4 h / 8 h, array | development Arm A / ladder |
| `dev_analyze`, `dev_freeze` | CPU | merge and export / freeze |
| `heldout_eval` | 1 GPU, 10 h, array | preflight, Arm A, then the ladder, one model per task |
| `arm_b`, `h5` | 1 GPU, 8 h / 6 h, array | Arm B; H5 (merges Arm A first, then `prepare`) |
| `*_2gpu` | 2 GPUs on one node, 24 h | the same, for the 72B pair |
| `*_api` | 2 CPUs, 24 h | the same, for served models |
| `final_export` | CPU | fertility, analyze, validate |

Every scoring job asks Slurm for `SIGUSR1` five minutes before its time limit
(`#SBATCH --signal=USR1@300`), so the runner stops cleanly between sites and the next submission
resumes.

### 8.3 The held-out chain: `submit_chain.sh`

[`sol/submit_chain.sh <run_id>`](../../../phase4/code/sol/submit_chain.sh) submitted Phase 3.3's whole
held-out stage at once (2026-10-07, 23:07 MST), **one task at a time** (`%1`):

```text
heldout_eval      models 0–18        %1
  → heldout_eval_2gpu   19, 20 (72B)  %1     afterany
  → arm_b               the 9 one-GPU instruct models   (12 h limit)
  → arm_b_2gpu          20
  → h5                  the 9 one-GPU instruct models   afterany + afterok on BOTH evaluation jobs
  → h5_2gpu             20                               afterok on both
  → final_export
```

`afterany` lets one failed task leave the rest running (it can be resubmitted with `P4_ARRAY`);
H5 uses `afterok`, because it derives its arms from the merged held-out Arm A and stores them for
good. The job ids are kept in `logs/submission_chain.env`.

### 8.4 Working with Sol from this laptop

Sol's SSH login needs Duo approval, and an automated session should not trigger Duo pushes on its
own. The practice in this project: the investigator runs the Sol commands (or opens one multiplexed
connection that later commands reuse), and results are copied back to `phase3_3/sol_results/`.
Pollers stop instead of reconnecting when a connection drops.

---

## 9. Running served models: the API path

Served models (Phase 4) need the network, not a GPU, so they run from the laptop. Three runs were
made this way: `dev-20261023a` (nine models), `dev-20261210a` (ten frontier models) and
`dev-20261215a` (twelve, for within-lab comparisons). The pipeline is the same as on Sol; what
differs is how a model is reached, pinned and kept answering.

### 9.1 The tools

- [`tools/run_api_local.sh <run_id>`](../../../phase4/code/tools/run_api_local.sh) runs preflight, then one process per
  served model, each running Arm A, the ladder and Arm B in order, plus fertility, each with its own
  log. Resuming is the same command. `P4_ARRAY=0,2,5` runs only those models (config indices);
  `P4_NO_FERTILITY=1` skips fertility (for a run in which a model does not answer).
- On Sol, the `*_api` profiles of `submit.sh` do the same on CPU nodes.
- [`runtime/asu_api.py`](../../../phase4/code/p4/runtime/asu_api.py) is the one place that knows the address and the
  key. The key is read from `ASU_RC_API_KEY` or from a file readable by its owner only
  (`~/.config/asu-rc/llm_api_key`, mode 600), goes only into the `Authorization` header, and is never
  printed, logged or written to a result.
- The scorer checks every answer against the pinned deployment and stops a cell that gets another
  one ([`api.py`](../../../phase4/code/p4/scoring/api.py); [`experiment_code.md` §6.4](experiment_code.md#64-served-models-apiapiscorer)).

### 9.2 Before a run: the list, the probe, the registry, the pins

| step | input → output | check |
|---|---|---|
| list and probe ([`voyager_models.py`](../../../phase4/code/tools/voyager_models.py)) | the API's model list → `configs/voyager/models_<date>.md` and `probe_<date>.md` (with JSON): which models return prompt log-probabilities (Arm A), which generate (Arm B), whether their margins sit on a bf16 grid | neutral prompts only (a sentence about a river, `def add(a, b):`); the key in no output file (a test) |
| register | the probe → `asu-rc/<name>` entries in [`registry.py`](../../../phase4/code/p4/governance/registry.py) (`serving="api"`, no GPUs, no base twin), the run's models added to `DEV_MODELS` in [`splits.py`](../../../phase4/code/p4/governance/splits.py) **before** the run | the run's source hashes include the registration |
| config | Phase 3.3's held-out config with only the models changed (`configs/dev_api.json`, `dev_api_frontier.json`, `dev_api_pairs.json`) | every served model meets exactly Phase 3.3's 3,030 sites; the figure script refuses otherwise |
| `run.py prefetch` | one request per model → `phase4/results/model_pins.json`: `"<served name>@<system fingerprint>"`, the tokenizer's fingerprint, the precision | pins are kept unless `--repin`; the third run added 12 and changed none |
| preflight | the deployment against its pin (one request each); no GPU checks | nine, ten and twelve `PASS` lines |

The service's list grew from 52 models (39 text models) on 2026-10-22 to 59 (45) on 2026-12-10 and
58 (44) on 2026-12-15. Some text models could not be used: the Kimi models serve generation only (no
prompt log-probabilities), and three send no fingerprint, so a redeployment could not be detected.
GLM-5.3 passed the probe of 2026-12-10, then answered 2 of 162 Arm A cells in nearly three hours; it
is left out of every result.

### 9.3 The network and retries

**The stall of 2026-10-23** (the first launch, 12:12–12:20). Two cells per model and three requests
per pair put 54 requests in flight, each on a new TLS connection. After five minutes only one model
had finished cells, and 8 of 9 processes read nothing for 20 seconds (`/proc/<pid>/io`). A stuck
socket showed why:

```text
ESTAB 0 2171 … timer:(on,10sec,10) rto:120000 backoff:10 … bytes_retrans:4206 … lastrcv:357653 … retrans:1/11 lost:3
```

The request's packets had been lost and resent 11 times, the wait doubling up to two minutes, with
no answer for 357 seconds; a single test request sent at the same moment answered in 0.23 s. The
service was fine; the laptop's path to it was dropping packets under 54 new connections. The
finished cells were atomic files, so nothing was lost.

**The fix.** Each thread keeps one connection and reuses it; a request gives up after 150 s and is
retried on a fresh connection, as are dropped connections and the answers 500 and 502–504, waiting
5, 10, 20 … s (at most 120); 429 waits 60 s; at most 8 tries
([`experiment_code.md` §6.4](experiment_code.md#64-served-models-apiapiscorer)). With 27 requests in
flight the relaunch read 0.8–9.7 MiB per 30 s per process within two minutes.

**Retries in the three runs.** Almost all were dropped connections (`RemoteDisconnected`: a reused
connection the server had already closed), and every retried request succeeded:

| run | what the logs count | of which `RemoteDisconnected` | the deepest attempt | notes |
|---|---|---:|---|---|
| `dev-20261023a` | 1,294 retries of 1,156 requests | 1,100 | the fourth | 1,167 of the retries DeepSeek-V4.1-Flash's, the busiest deployment; also 147 × 503, 46 × 500, 1 timeout |
| `dev-20261210a` | 2,389 requests retried (counted from the relaunch, which overwrote the first launch's logs) | almost all | the fourth | Hy4 the most (687), Llama 4 Maverick the fewest (4) |
| `dev-20261215a` | about 3,580 retries; 3,552 requests needed a second attempt, 10 a third, 7 a fourth | 3,532 | the eighth (3 requests, MiMo-V2.6-Flash's crash-guarded cell) | 22 timeouts (Hy4-Flash stopped answering for a few minutes, twice), a few 5xx, 5 SSL errors |

### 9.4 Three runs from the laptop

- **Cells side by side.** A served model's cells wait on the network, so `P4_API_CELL_WORKERS` cells
  of one model run at once (1 by default; DeepSeek-V4.1-Flash 2–3, Hy4-Flash 3), staying within the
  gateway's advice of 4–8 requests per model. Rows are written from one thread and equal the serial
  loop's (a test).
- **Slow deployments set the pace.** October: DeepSeek-V4.1-Flash took 5 h 43 min of the run's
  5 h 56 min. Third run: Hy4-Flash answered about 31 Arm A cells an hour all day and finished the
  next morning.
- **Detached, and stopped only by exact process ids.** On 2026-12-10 a `pgrep -f` pattern matched
  the shell that ran it and ended every model process (09:43); the run was relaunched at 12:09
  with `setsid`, and resumed from its finished cells. Since then a process is stopped by its own id.
- **A closed lid suspends the laptop.** On 2026-12-15 the lid was closed at 17:28 with Hy4-Flash at
  13 of 20 Arm B cells; at 08:36 the process resumed by itself and its in-flight requests were
  retried. The finishing script now blocks idle sleep (`systemd-inhibit`); a closed lid still
  suspends.
- **Deployments that misbehave are refused, not patched.** Muse Spark Open's ladder (no
  log-probabilities for whole 1,024-token blocks), a Qwen4 ladder cell (one answer with a missing
  log-probability; complete on its first retry) and a MiMo-V2.6-Flash cell (a server crashed while
  answering, and the service's crash guard refused the same request until 17:00) all failed loudly
  in the scorer, and were retried or left out by name.

### 9.5 Finishing: the re-test, fertility, the figures and the paper's numbers

[`phase4/scripts/finalize_paper_results.sh`](../../../phase4/scripts/finalize_paper_results.sh)
(2026-12-16; it replaced `finalize_served_results.sh`, kept as the record of 2026-12-10), from the
repository root, in about 45 minutes:

1. fertility and the export of the last run (`SKIP_EXPORT=1` reuses a current export);
2. the re-test: 300 Arm A sites per model scored again by the same pinned deployments
   ([`retest_api.py`](../../../phase4/code/tools/retest_api.py); `SKIP_RETEST=1` reuses it);
3. every served run drawn with Phase 3.3 into `phase4/results/paper_final/`
   ([`paper_figures_api.py`](../../../phase4/code/tools/paper_figures_api.py)): four figures at the printed size, ten
   LaTeX tables, the CSV tables T1–T7, TA1, TA2, `CAPTIONS.md` and `PROVENANCE.md`. It refuses on
   any number that differs from a run's export, on any served model that misses a site (except
   those left out by name, with their reason: GLM-5.3 everywhere, Muse Spark Open's ladder), and it
   checks every Kaplan–Meier median exactly (D14);
4. the paper's `preamble/numbers.tex` regenerated by [`paper_numbers.py`](../../../phase4/scripts/paper_numbers.py)
   (51 LaTeX commands, each naming its source file and the file's hash);
5. the figures and tables copied into `papers/acl2027/`, and checked for identifying text.

Fertility for a run whose models are not all answering is computed afterwards by
[`fertility_api.py`](../../../phase4/code/tools/fertility_api.py): the same rows as `run.py <stage> fertility`, leaving
out a model that does not answer.

## 10. The export: 19 CSVs, 12 plots, 10 reports

`run.py export --run …` (or `<stage> analyze`, which merges first) builds everything from the merged
rows and manifests only; no model is touched. The registry of outputs is
[`reporting/artifacts.py`](../../../phase4/code/p4/reporting/artifacts.py), so a summary can neither
miss a file nor count a stale one.

### 10.1 The 19 CSVs ([`export.py`](../../../phase4/code/p4/reporting/export.py))

| CSV | one row per | holds |
|---|---|---|
| `site_inventory` | planned site | family, lexicon, template, terminal, stratum, prefix length |
| `split_exclusion_audit` | cell class, dropped site, empty grid cell, excluded row | why anything is missing |
| `run_completeness` | experiment | expected, done, missing, failed, corrupt cells; merged hash |
| `failed_cells` | failed cell | the error and where |
| `job_provenance` | job | git, config hash, node, versions, GPU, dtype, revisions |
| `fertility` | tokenizer × family × lexicon | tokens per character and relative to 3DOM |
| `arm_a_long` | Arm A row | every scored margin with all its fields |
| `rule_effect` | model × family × lexicon × stratum | reversion with its interval; rule effect against each control with its interval |
| `paraphrase` | model × family × prompt variant | reversion and mean margin per framing, and their range |
| `extinction_rung_long` | ladder row | every rung's margin with its demonstration ids |
| `kstar_survival` | site curve, and model × family | `k*` and diagnostics; Kaplan–Meier for both populations; curve shapes |
| `h4_predictions` | pair × site | risk, label, baselines, calibrated probability and its source |
| `h4_metrics_baselines_calibration` | pair × family | AUROC, AP, P@k, Brier, ECE, calibration, differences with intervals, C1–C3 |
| `arm_b_generations` | generation | prompt hash, raw output, extracted program, bucket, site observations |
| `arm_b_hurdle` | model × family × lexicon × stratum | buckets, reach, reversion given reach, product |
| `h5_budget_outcomes` | model × family × lexicon × arm × seed | repaired and control counts, silent errors, the per-symbol metric, control degradation |
| `h5_ir_proof` | repair | checks and mismatches |
| `h2_did` | — | `NOT TESTABLE` and why |
| `power` | scenario | development stage only; `NOT RUN` in a held-out export |

A CSV with no data still exists, with one row saying `NOT RUN` or `NOT TESTABLE` and why: never a
placeholder number.

### 10.2 Plots and reports

[`plots.py`](../../../phase4/code/p4/reporting/plots.py) draws 12 diagnostic figures, each as PNG and
SVG (margins and reversion, the rule-effect forest, family × mapping × model × stratum, fertility,
extinction trajectories with Kaplan–Meier, paraphrase sensitivity, size and tokenizer, H2, H4 ROC
and PR and calibration, H5 benefit, Arm B hurdle, power). They are registered outputs of the frozen
code: dense, stamped, and not for a paper; the paper figures come from the scripts of §11.
[`reports.py`](../../../phase4/code/p4/reporting/reports.py) writes 10 Markdown reports:
`RUN_SUMMARY`, `METHODS_AND_PROVENANCE`, `QUALITY_CONTROL`, `DEVELOPMENT_RESULTS`,
`HELDOUT_RESULTS`, `HYPOTHESIS_RESULTS`, `PLAIN_LANGUAGE_RESULTS`, `POWER_ANALYSIS`, `DEVIATIONS`
and `REPRODUCTION`.

---

## 11. After the run: the scripts outside the frozen code

Analyses decided after the freeze run **outside** the frozen code, from the exported files, write
only to `analysis_addenda/`, and refuse if they cannot first reproduce the frozen numbers they
build on.

| script | when | what |
|---|---|---|
| [`scale_analysis.py`](../../../phase3_2/sol/scripts/scale_analysis.py) | specified by D11 before any held-out outcome | the six size slopes with template intervals and Holm (`analysis_addenda/d11_scale/`) |
| [`paper_figures.py`](../../../phase3_2/sol/scripts/paper_figures.py) | 2026-10-09 | 10 figures and 16 tables for the paper; checks every number against the export first |
| [`exploratory_checks.py`](../../../phase3_2/sol/scripts/exploratory_checks.py) | 2026-10-09, post hoc | own-base against other-lineage H4; roles by rung; adaptation by density, role and model kind |
| [`analysis_revision.py`](../../../phase4/code/tools/analysis_revision.py) | D9, 2026-10-07 | re-derives a run's tables from its saved measurements and proves the measurements unchanged (652 inputs byte-identical) |
| [`fix_heldout_problems.py`](../../../phase4/scripts/fix_heldout_problems.py) | D13, 2026-10-21, post hoc | F1 cross-fitted calibration, F2 H5's registered test, F4 its split, F5 Arm B extraction, F6 H4 per role (`analysis_addenda/phase4_fixes/`) |
| [`retest_api.py`](../../../phase4/code/tools/retest_api.py) | Phase 4 | re-scores 300 sampled margins per served model, to measure batching noise |
| [`paper_figures_api.py`](../../../phase4/code/tools/paper_figures_api.py) | Phase 4 | the served models beside Phase 3.3's instruct models |
| [`compare_with_phase3_3.py`](../../../phase4/code/tools/compare_with_phase3_3.py) | Phase 4 | runs the frozen pipeline and the copy side by side and compares every CSV byte for byte |
| [`verify_copy.py`](../../../phase4/code/tools/verify_copy.py) | Phase 4 | checks every copied file against its origin and the manifest |
| [`fertility_api.py`](../../../phase4/code/tools/fertility_api.py) | 2026-12-10 | fertility for a run's served models, leaving out one that does not answer |
| [`km_median_d14.py`](../../../phase4/scripts/km_median_d14.py) | D14, 2026-12-10 | reproduces every exported Kaplan–Meier median and interval with the old arithmetic, then recomputes them exactly (`analysis_addenda/km_median_d14/`) |
| [`h5_corrected_test_d15.py`](../../../phase4/scripts/h5_corrected_test_d15.py) | D15, registered 2026-12-10 | reproduces D13's H5 test, checks the re-run (the 16 cells), then applies the registered test to the corrected rows (`analysis_addenda/h5_d15/`); `--simulate` checks the machinery; waits for the Sol re-run |
| [`finalize_paper_results.sh`](../../../phase4/scripts/finalize_paper_results.sh) | 2026-12-16 | finishes the last served run and draws all three with Phase 3.3 into `phase4/results/paper_final/` (§9.5); `finalize_served_results.sh` is its record of 2026-12-10 |
| [`paper_numbers.py`](../../../phase4/scripts/paper_numbers.py) | 2026-12-10 | writes the paper's `preamble/numbers.tex`: 51 commands, each with its source file and hash; the corrected H5 numbers print a red TODO until D15's result exists |

Four result files are larger than GitHub's 100 MB limit (`merged/arm_a.jsonl`,
`merged/primary.jsonl`, `merged/h5.jsonl`, `csv/arm_a_long.csv`); they are stored gzipped, with
their SHA-256 in `LARGE_FILES.sha256`, and `phase3_3/sol_results/restore_large_files.sh` restores
and verifies them after a fresh clone.

---

## 12. The tests

`phase4/code/tests/` held **240 tests in 15 files** on 2026-10-28 (246 in 17 on 2026-12-17; the two new files are at the end of the table), run by a dependency-free runner
(`python3 tests/run_tests.py [pattern] [-v]`; no pytest in this repository). A test that needs a
missing optional dependency is reported **BLOCKED**, never passed; the exit code is 1 on any
failure, 5 if anything is blocked, 0 only when everything passed. The runner always uses a fresh
temporary results root, so a test can never touch real data (on Sol it once did, defect R8).

| file | tests | what it guards |
|---|---:|---|
| `test_stop_ship.py` | 31 | each stop-ship defect, showing the old behaviour failing where possible |
| `test_phase3_2.py` | 36 | the families, templates, lexicon family and margins, on `lark` alone |
| `test_metric_and_report_corrections.py` | 20 | D9: tie-safe AP and P@k, power scenarios, report counts, figure footers |
| `test_splits_freeze.py` | 20 | split locks, the immutable freeze, the unlock |
| `test_analysis.py` | 19 | H4 metrics and criteria, Arm B, the H5 proof, H2, power |
| `test_shards_resume.py` | 19 | atomic shards, resume, duplicates, corruption, deterministic merge, incompatible configs |
| `test_prereg_env.py` | 16 | the frozen preregistration (its SHA-256), configs, dependency preflight |
| `test_scorer_repair.py` | 14 | the semantic scorer against extra, missing, duplicated and reordered operations |
| `test_sites.py` | 12 | site enumeration and classification (the colour-literal hazard; the token-type map) |
| `test_phase4_design.py` | 12 | Phase 4's own folders, split, labels and preregistration |
| `test_api_scorer.py` | 11 | the API scorer against a stand-in server; the key never reaching an output |
| `test_phase3_scoring.py` | 11 | the scoring module; the fake model's planted bias is recovered |
| `test_e2e.py` | 8 | a fake-model run end to end: dev → analysis → freeze → unlock → held-out |
| `test_model_scale.py` | 6 | D10: models above 3B, the 2-GPU profile, `submit.sh` against a stand-in `sbatch` |
| `test_voyager_models.py` | 5 | the model list and probe tool against a stand-in API |

| `test_d14_d15.py` | 4 | D14: the exact median where the old code was one switch late, and a case where nothing may change; D15: each instruct model scored with its own targeted repair, and a config that scores one arm only |
| `test_fertility_api.py` | 2 | the served fertility tool gives the same rows as the pipeline's, and leaves out a model that does not answer |

`phase4/tests/test_fix_heldout_problems.py` adds 6 tests for the D13 script.

**Updated 2026-12-17:** the suite now holds **246 tests in 17 files**, and all 246 passed that day
(0 failed, 0 blocked; 8 min 26 s). Both defects found in October (the Kaplan–Meier boundary and the
shared H5 repair name) are now covered by `test_d14_d15.py`, written before their corrections were
applied.

---

## 13. The real runs, in numbers

| run | what | cells | rows | compute |
|---|---|---|---|---|
| `dev-20261006a` | development: 4 Qwen2.5-Coder checkpoints (0.5B, 1.5B, base and instruct), `dom` × 4 development lexicons, 852 sites | Arm A 192, ladder 112 | Arm A 10,224; ladder 16,000 | Sol A100 |
| `heldout-20261007a` | confirmatory: 21 checkpoints, both families × 5 held-out lexicons, 3,030 sites | Arm A 3,402; ladder 840; Arm B 200; H5 3,780 | Arm A 190,890; ladder 84,000; Arm B 7,800 generations; H5 212,100 | 40.8 A100 GPU-hours |
| `dev-20261023a` | Phase 4, exploratory: 9 served models, the same 3,030 sites | Arm A 1,458; ladder 360; Arm B 180 | Arm A 81,810; ladder 36,000; Arm B 7,020 generations | no GPU of ours; 5 h 56 min |
| `dev-20261210a` | Phase 4, exploratory: 10 frontier models, 117B to about 1T (GLM-5.3 stopped, left out) | Arm A 1,620; ladder 390; Arm B 200 | Arm A 90,900; ladder 37,200; Arm B 7,800 generations | 09:17 → 18:28, stopped 09:43–12:09 |
| `dev-20261215a` | Phase 4, exploratory: 12 models, two sizes of one lab and instruct against thinking | Arm A 1,944; ladder 480; Arm B 240 | Arm A 109,080; ladder 48,000; Arm B 9,360 generations | 2026-12-15 08:59 → 12-16 08:55 |
| `dev-20261211-h5fix` | **D15, pending:** Phase 3.3's 100 targeted H5 cells, each model with its own repair | the targeted arm only | – | about 1–2 A100 GPU-hours on Sol |

The held-out GPU-hours split as: evaluation 7.47 + 2 × 3.60, Arm B 8.37 + 2 × 3.46, H5 5.71 + 2 ×
2.55 (the 2 × for the 72B pair on two GPUs). Small models are slower in Arm B than their size
suggests: they ramble to the 192-token cap, while large models stop after the program. A re-score
of H5's 100 targeted cells (§11.6 of the code guide) is one of its seven arms: about 1.5 A100
GPU-hours. That re-score is D15's run, `dev-20261211-h5fix`, registered and not yet run.

---

## 14. Reproducing a result

From the repository root, with the project's virtual environment:

```bash
# restore the large files after a fresh clone
bash phase3_3/sol_results/restore_large_files.sh heldout-20261007a

# rebuild a run's 19 CSVs, plots and reports from its saved measurements (no model needed)
P4_RESULTS_ROOT=<a copy of phase3_3/sol_results> python3 phase4/code/run.py export --run heldout-20261007a

# the after-run analyses
python3 phase3_2/sol/scripts/scale_analysis.py --run heldout-20261007a
python3 phase3_2/sol/scripts/paper_figures.py  --run heldout-20261007a
python3 phase4/scripts/fix_heldout_problems.py          # refuses on any mismatch with the frozen numbers

# the two pipelines side by side, and the test suites
python3 phase4/code/tools/compare_with_phase3_3.py --real-dev
python3 phase4/code/tests/run_tests.py
python3 phase3_2/sol/tests/run_tests.py

# the served models: restore a run's large files, then redraw every served figure and table, and
# the paper's numbers, from the three runs' saved rows (no model needed; refuses on any mismatch)
bash phase4/results/restore_large_files.sh dev-20261215a
SKIP_EXPORT=1 SKIP_RETEST=1 bash phase4/scripts/finalize_paper_results.sh

# D14: the registered medians, reproduced then corrected
python3 phase4/scripts/km_median_d14.py --run-dir phase3_3/sol_results/heldout-20261007a

# D15, once the Sol re-run is copied back (the commands are in
# explanations/phase4/december_2026_fixes_and_frontier_run.md §2.3)
python3 phase4/scripts/h5_corrected_test_d15.py --fix-run phase4/results/dev-20261211-h5fix
python3 phase4/scripts/h5_corrected_test_d15.py --simulate      # the machinery alone, any time
```

Work on a copy of a results folder when re-exporting: an export rewrites `csv/`, `plots/` and
`reports/` in place (`analysis_revision.py` exists to do this with a recorded before and after).

---

## 15. Practice

**Question 1.** A job is killed while writing a cell. What is lost, and what does the next run do?

**Answer:** Only that cell: its temporary file never became a shard, and it has no done-marker. The
next run sees it as `missing` and scores it again; the abandoned temporary file is cleaned after 15
minutes.

**Question 2.** Why must a run id start with its stage?

**Answer:** So that development and held-out outputs can never share a folder:
`RunConfig.validate` refuses an id without its stage's prefix, and each command group (`dev …`,
`heldout …`) refuses a run of another stage with exit code 2.

**Question 3.** Someone edits `p4/analysis/h4.py` after the unlock and runs `heldout analyze`. What
happens?

**Answer:** `load_unlock` finds a source hash that differs from the freeze and raises
`SplitViolation`: held-out scoring and analysis must run the frozen code.

**Question 4.** Why does H5 wait with `afterok` on both evaluation jobs, when Arm B only waits with
`afterany`?

**Answer:** H5 chooses its arms from the merged held-out Arm A and stores them for good; starting on
an incomplete Arm A would freeze arms derived from partial data.

**Question 5.** Where is the API key, and how could it leak into the public repository?

**Answer:** In `~/.config/asu-rc/llm_api_key` (mode 600) or the environment; only `asu_api.py`
reads it, and only into a request header. It could leak only through a message or log line that
quotes a request, so none does: retries are logged without it, the probe tool cuts gateway error
texts to their first sentence, and a test checks that no output of a scored run contains the key.

**Question 6.** What does `PARTIAL` in `run_completeness.csv` tell you, and what must a report do
with it?

**Answer:** Some expected cells are missing, failed or corrupt; the merged rows are real but
incomplete, and every report built from them is labelled PARTIAL.

**Question 7.** Why are the paper figures not the plots in `plots/`?

**Answer:** The plots are registered outputs of the frozen code, kept as they are; the paper's
figures were decided after the results, so they come from a separate script that first reproduces
the frozen numbers and writes only to `analysis_addenda/`.

**The questions below were added on 2026-12-17.**

**Question 8.** The first launch of 2026-10-23 stalled with 54 requests in flight, though the service
answered a test request in 0.23 s. Where was the problem, and what fixed it?

**Answer:** In the laptop's path to the service, which dropped packets under 54 new TLS connections,
so TCP waited up to two minutes between resends. One reused connection per thread, a 150 s limit
and a retry on a fresh connection fixed it; 27 requests in flight then ran smoothly.

**Question 9.** A served run must be stopped. Why not `pkill -f <pattern>`?

**Answer:** A pattern can match the shell that runs it, as on 2026-12-10, when it ended every model
process. Stop processes by their exact ids; finished cells survive anyway (they are atomic files).

**Question 10.** What does `finalize_paper_results.sh` refuse, and why does that matter for the paper?

**Answer:** Any drawn number that differs from a run's export, any served model that misses a site
unless it is left out by name with its reason, and any inexact Kaplan–Meier median. Every number in
the paper is then traceable to a run's own files.

**Question 11.** D15's re-run comes back. Which check runs before any corrected H5 number is
computed, and what happens if it fails?

**Answer:** In the 16 cells already scored as designed, every re-scored margin must equal the
registered one within $10^{-3}$ nats, with the same sign (4,523 margins). If not, the re-run is not
used, and H5 is reported as not tested as designed.
