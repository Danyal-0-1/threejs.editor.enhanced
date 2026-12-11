#!/bin/bash
# h5fix_d15.sh — deviation D15 on Sol: H5's targeted arm of Phase 3.3's held-out run, scored again,
# each instruct model with ITS OWN repair (phase3_2/PREREGISTRATION.md, D15).
#
# On a Sol login node, from ~/phase4_experiment_sol/repo/phase4/code/sol, in this order:
#   bash h5fix_d15.sh init     # once: the run folder, Phase 3.3's held-out Arm A copied in, the arms checked
#   bash h5fix_d15.sh submit   # the GPU jobs: nine instruct models on one A100, Qwen2.5-72B-Instruct on two
#   bash h5fix_d15.sh status   # progress (squeue and finished cells)
#   bash h5fix_d15.sh merge    # after every job ended: merge, then the D15 checks on the laptop
#
# What it scores: the targeted arm only (configs/dev_h5fix_d15.json: h5.arms = ["targeted"]) of the
# 100 instruct cells (10 models x 2 grammars x 5 held-out lexicons), every site, with Phase 3.3's
# pinned revisions, environment, prompts and seeds. About one seventh of Phase 3.3's H5 compute.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$HERE"
# shellcheck disable=SC1091
source sol.env
# shellcheck disable=SC1091
source env/activate.sh
RUN="${D15_RUN:-dev-20261211-h5fix}"
P33="${D15_SOURCE_RUN:-$HOME/phase3-3_experiment_sol/results/heldout-20261007a}"
RD="$P4_RESULTS_ROOT/$RUN"
INSTRUCT_1GPU="1,3,5,7,9,12,14,16,18"      # indices in configs/dev_h5fix_d15.json (= Phase 3.3's held-out order)
INSTRUCT_2GPU="20"                         # Qwen/Qwen2.5-72B-Instruct

case "${1:-}" in
  init)
    [ -f "$P33/merged/arm_a.jsonl" ] || { echo "missing $P33/merged/arm_a.jsonl" >&2; exit 1; }
    [ -f "$P33/manifests/h5_arms.json" ] || { echo "missing $P33/manifests/h5_arms.json" >&2; exit 1; }
    "$P4_PY" ../run.py dev init --config ../configs/dev_h5fix_d15.json --run "$RUN"
    mkdir -p "$RD/merged"
    cp -p "$P33/merged/arm_a.jsonl" "$RD/merged/arm_a.jsonl"
    sha256sum "$P33/merged/arm_a.jsonl" "$RD/merged/arm_a.jsonl"
    # Re-derive the arms and check them against the registered ones: same roles for every
    # grammar x lexicon x model x arm x seed (only the repaired lexicons' names may differ).
    "$P4_PY" - "$RUN" "$P33/manifests/h5_arms.json" <<'PY'
import json, os, sys
sys.path.insert(0, os.path.join(os.getcwd(), ".."))
import p4  # noqa: F401
from p4.experiments import h5
from p4.runtime import config as CFG
run, reg_path = sys.argv[1], sys.argv[2]
rd = CFG.run_dir(run)
cfg = CFG.RunConfig.from_dict(json.load(open(os.path.join(rd, "manifests", "run_config.json")))["config"])
new = h5.prepare(cfg, rd)
reg = json.load(open(reg_path))
key = lambda arms: {(k, a["arm"], a["seed"]): tuple(a["roles"]) for k, v in arms.items() for a in v}
kn, kr = key(new["arms"]), key(reg["arms"])
if kn != kr:
    bad = sorted(k for k in set(kn) | set(kr) if kn.get(k) != kr.get(k))[:10]
    raise SystemExit(f"REFUSED: the re-derived arms differ from the registered ones: {bad}")
print(f"arms: {len(kn)} grammar x lexicon x model x arm entries, every role set equal to the registered one")
print(f"proofs: {len(new['proofs'])} repairs proved, all passed: {all(p['passed'] for p in new['proofs'].values())}")
PY
    echo "init done: $RD. Next: bash h5fix_d15.sh submit"
    ;;
  submit)
    [ -f "$RD/manifests/h5_arms.json" ] || { echo "run 'bash h5fix_d15.sh init' first" >&2; exit 1; }
    P4_ARRAY="$INSTRUCT_1GPU" bash submit.sh h5 "$RUN"
    P4_ARRAY="$INSTRUCT_2GPU" bash submit.sh h5_2gpu "$RUN"
    ;;
  status)
    squeue -u "$USER" -o "%.18i %.12j %.8T %.10M %.6D %R" | grep -E "JOBID|p4-h5" || true
    echo "finished H5 cells: $(find "$RD/checkpoints/h5" -name '*.done.json' 2>/dev/null | wc -l) of 540 expected"
    ;;
  merge)
    "$P4_PY" ../run.py merge --run "$RUN" --experiment h5
    echo "Now copy $RD to the laptop (phase4/results/$RUN) and run there:"
    echo "  run/.venv/bin/python phase4/scripts/h5_corrected_test_d15.py --fix-run phase4/results/$RUN"
    ;;
  *)
    sed -n 2,14p "$0"; exit 2 ;;
esac
