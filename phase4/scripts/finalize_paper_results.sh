#!/bin/bash
# finalize_paper_results.sh — after the third served run (dev-20261215a) has finished scoring:
#   fertility and export for it, re-score a sample, then draw ALL served runs with Phase 3.3 into
#   the paper's final results folder (phase4/results/paper_final/), regenerate the paper's numbers,
#   and copy the figures and LaTeX tables into the paper.
#
#   bash phase4/scripts/finalize_paper_results.sh            (from the repository root; about 45 minutes:
#                                                             the export about 20, the re-test 15-20)
#   SKIP_EXPORT=1 bash phase4/scripts/finalize_paper_results.sh   (the export is current; not redone)
#   SKIP_RETEST=1 ...                                         (the re-test exists; not redone)
#
# It replaces finalize_served_results.sh (2026-12-10, two runs; kept as the record of how
# paper_figures_served/ was made). Every step refuses rather than guess: the figure script checks
# each number against the exports, refuses a served model that does not cover every site (except the
# ones left out below), and checks every Kaplan-Meier median exactly (deviation D14).
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/../.."
export P4_RESULTS_ROOT="$PWD/phase4/results"
PY=run/.venv/bin/python
RUN=dev-20261215a                                   # the run to finish here
RUNS="dev-20261023a dev-20261210a $RUN"             # every served run, drawn together
# Left out of every result: GLM-5.3 (dev-20261210a), whose deployment answered 2 of its 162 Arm A
# cells in nearly three hours on 2026-12-10, and did not answer the probe of 2026-12-15 either.
EXCLUDE="asu-rc/glm-5-3"
# Left out of the ladder only (their Arm A and Arm B stay), one reason each, in the same order:
#  - Muse Spark Open (dev-20261210a): its deployment returns no prompt log-probabilities for the
#    first 1,024 tokens of any longer prompt, so its 10 ladder cells were refused.
NO_LADDER=("asu-rc/muse-spark-open")
NO_LADDER_WHY=("its deployment returned no log-probabilities for the first 1,024 tokens of any longer prompt, so the ladder's prompts (up to 32 worked examples) could not be scored")
# Models of THIS run to leave out, if any did not finish (empty: none). Set before running, e.g.
#   RUN_EXCLUDE="asu-rc/glm-5-2" RUN_EXCLUDE_WHY="..." bash phase4/scripts/finalize_paper_results.sh
RUN_EXCLUDE="${RUN_EXCLUDE:-}"
RUN_EXCLUDE_WHY="${RUN_EXCLUDE_WHY:-}"
OUT=phase4/results/paper_final                      # the results the paper is written from
PAPER=papers/acl2027
P33F=phase3_3/sol_results/heldout-20261007a/analysis_addenda/paper_figures

if ps -eo args | grep -q "[r]un.py dev run --run $RUN"; then
  echo "finalize: $RUN is still scoring; run this when every model has finished" >&2
  exit 1
fi
if [ -n "$RUN_EXCLUDE" ] && [ -z "$RUN_EXCLUDE_WHY" ]; then
  echo "finalize: RUN_EXCLUDE needs RUN_EXCLUDE_WHY" >&2
  exit 2
fi
if [ "${#NO_LADDER[@]}" -ne "${#NO_LADDER_WHY[@]}" ]; then
  echo "finalize: NO_LADDER needs one reason per model in NO_LADDER_WHY" >&2
  exit 2
fi

echo "== 0. fertility of $RUN (the served tokenizers; skipped during the run)"
if [ ! -f "phase4/results/$RUN/manifests/fertility.json" ]; then
  if [ -n "$RUN_EXCLUDE" ]; then
    "$PY" phase4/code/tools/fertility_api.py --run "$RUN" --exclude $RUN_EXCLUDE --reason "$RUN_EXCLUDE_WHY"
  else
    "$PY" phase4/code/tools/fertility_api.py --run "$RUN"
  fi
fi

echo "== 1. merge and export $RUN"
if [ "${SKIP_EXPORT:-0}" = 1 ]; then
  echo "   skipped (SKIP_EXPORT=1): the export of $(date -r "phase4/results/$RUN/csv/arm_a_long.csv" "+%F %T") is used"
else
  "$PY" phase4/code/run.py dev analyze --run "$RUN"
fi
"$PY" phase4/code/run.py validate --run "$RUN" || \
  echo "   validate: INCOMPLETE (expected only for the models left out above: ${RUN_EXCLUDE:-none of this run}; of the ladder: ${NO_LADDER[*]})"

echo "== 2. re-score a sample of every served model of $RUN (the same pinned deployments)"
if [ "${SKIP_RETEST:-0}" = 1 ]; then
  echo "   skipped (SKIP_RETEST=1)"
elif [ -n "$RUN_EXCLUDE" ]; then
  "$PY" phase4/code/tools/retest_api.py --run "$RUN" --exclude $RUN_EXCLUDE
else
  "$PY" phase4/code/tools/retest_api.py --run "$RUN"
fi

echo "== 3. figures and tables: Phase 3.3's instruct models and every served model of $RUNS"
"$PY" phase4/code/tools/paper_figures_api.py --run $RUNS --exclude $EXCLUDE $RUN_EXCLUDE --out "$OUT" \
  --exclude-ladder "${NO_LADDER[@]}" --exclude-ladder-reason "${NO_LADDER_WHY[@]}"

echo "== 4. the paper's numbers (preamble/numbers.tex)"
PROV=""
[ -f phase3_3/sol_results/heldout-20261007a/analysis_addenda/h5_d15/D15_h5_registered_test.csv ] || \
  PROV="H5's corrected test (D15) awaits the Sol re-run"
"$PY" phase4/scripts/paper_numbers.py --served-figures "$OUT" ${PROV:+--provisional "$PROV"}

echo "== 5. the figures and tables into the paper"
for f in fig_scale fig_table_effect fig_examples fig_generation; do
  cp -p "$OUT/$f.pdf" "$PAPER/figures/$f.pdf"
done
for t in tab1_models tab2_h4 tab3_adaptation tab5_pairs tabE1_all_models tabF1_reversion tabF2_rule_effect \
         tabF3_adaptation tabF4_generation tabG1_served_checks; do
  cp -p "$OUT/tables/$t.tex" "$PAPER/tables/$t.tex"
done
cp -p "$P33F/figA1_calibration.pdf" "$PAPER/figures/figA1_calibration.pdf"
cp -p "$P33F/figA2_paraphrase.pdf"  "$PAPER/figures/figA2_paraphrase.pdf"
cp -p "$P33F/figA3_roles.pdf"       "$PAPER/figures/figA3_roles.pdf"

echo "== 6. anonymity of everything copied into the paper"
for f in "$PAPER"/figures/*.pdf; do
  if pdftotext "$f" - 2>/dev/null | grep -q -i -E "\bASU\b|\bSol\b|Voyager|asu-rc|Khorami|Gowda"; then
    echo "   IDENTIFYING TEXT in $f" >&2; exit 1
  fi
done
if grep -l -i -E "\bASU\b|Voyager|asu-rc|Khorami|Gowda" "$PAPER"/tables/*.tex; then
  echo "   IDENTIFYING TEXT in the tables above" >&2; exit 1
fi
echo "done. Results: $OUT (start with $OUT/README.md and CAPTIONS.md). Paper: commit and push $PAPER."
