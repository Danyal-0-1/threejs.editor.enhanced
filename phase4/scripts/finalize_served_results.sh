#!/bin/bash
# finalize_served_results.sh — after the frontier run (dev-20261210a) has finished scoring:
#   export it, re-score a sample, draw the served-model figures for BOTH served runs together,
#   regenerate the paper's numbers, and copy the final figures into the paper.
#
#   bash phase4/scripts/finalize_served_results.sh            (from the repository root; about 45 minutes:
#                                                              the export 20, the re-test 15-20)
#   SKIP_EXPORT=1 bash phase4/scripts/finalize_served_results.sh   (the export is already current, e.g. after
#                                                              a later step failed; it is not redone)
#
# Every step refuses rather than guess: the figure script checks each number against the exports,
# refuses a served model that does not cover every site (except the one left out below), and
# checks every Kaplan-Meier median exactly (deviation D14).
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/../.."
export P4_RESULTS_ROOT="$PWD/phase4/results"
PY=run/.venv/bin/python
RUN=dev-20261210a
# GLM-5.3's deployment answered 2 of its 162 Arm A cells in nearly three hours (timeouts of 150 s,
# request after request); its process was stopped on 2026-12-10. It is left out of every result.
EXCLUDE="asu-rc/glm-5-3"
# Muse Spark Open's deployment returns no prompt log-probabilities for the first 1,024 tokens of any
# prompt longer than 1,024 tokens (probed 2026-12-10: 1,080 tokens -> positions 1-1,024 missing;
# 18,000 -> 1-17,408). The ladder's prompts carry up to 32 worked examples, so all 10 of its ladder
# cells were refused by the scorer. Its Arm A and Arm B are complete (every value checked present),
# so it stays in those and is left out of the ladder results only.
NO_LADDER="asu-rc/muse-spark-open"
NO_LADDER_WHY="its deployment returned no log-probabilities for the first 1,024 tokens of any longer prompt, so the ladder's prompts (up to 32 worked examples) could not be scored"
OUT=phase4/results/paper_figures_served          # both served runs, drawn together
PAPER=papers/acl2027
P33F=phase3_3/sol_results/heldout-20261007a/analysis_addenda/paper_figures

if ps -eo args | grep -q "[r]un.py dev run --run $RUN"; then
  echo "finalize: $RUN is still scoring; run this when every model has finished" >&2
  exit 1
fi

echo "== 0. fertility (the served tokenizers; skipped during the run because it needs every model)"
if [ ! -f "phase4/results/$RUN/manifests/fertility.json" ]; then
  "$PY" phase4/code/tools/fertility_api.py --run "$RUN" --exclude $EXCLUDE \
    --reason "GLM-5.3's deployment did not answer in time (stopped 2026-12-10)"
fi

echo "== 1. merge and export $RUN"
if [ "${SKIP_EXPORT:-0}" = 1 ]; then
  echo "   skipped (SKIP_EXPORT=1): the export of $(date -r "phase4/results/$RUN/csv/arm_a_long.csv" "+%F %T") is used"
else
  "$PY" phase4/code/run.py dev analyze --run "$RUN"
fi
"$PY" phase4/code/run.py validate --run "$RUN" || \
  echo "   validate: INCOMPLETE is expected, for $EXCLUDE and $NO_LADDER's ladder only (the figure script checks every other model)"

echo "== 2. re-score a sample of every served model (the same pinned deployments)"
"$PY" phase4/code/tools/retest_api.py --run "$RUN" --exclude $EXCLUDE

echo "== 3. figures and tables: Phase 3.3's instruct models, then all served models of both runs"
"$PY" phase4/code/tools/paper_figures_api.py --run dev-20261023a "$RUN" --exclude $EXCLUDE --out "$OUT" \
  --exclude-ladder $NO_LADDER --exclude-ladder-reason "$NO_LADDER_WHY"

echo "== 4. the paper's numbers (preamble/numbers.tex)"
PROV=""
[ -f phase3_3/sol_results/heldout-20261007a/analysis_addenda/h5_d15/D15_h5_registered_test.csv ] || \
  PROV="H5's corrected test (D15) awaits the Sol re-run"
"$PY" phase4/scripts/paper_numbers.py --served-figures "$OUT" ${PROV:+--provisional "$PROV"}

echo "== 5. the figures into the paper (figures/<name>.pdf replaces its placeholder box)"
cp -p "$OUT/fig1_reversion.pdf"   "$PAPER/figures/fig2_reversion.pdf"
cp -p "$OUT/fig3_scale.pdf"       "$PAPER/figures/fig3_scale.pdf"
cp -p "$OUT/fig4_adaptation.pdf"  "$PAPER/figures/fig4_adaptation.pdf"
cp -p "$OUT/fig5_generation.pdf"  "$PAPER/figures/fig5_generation.pdf"
cp -p "$OUT/figA1_precision.pdf"  "$PAPER/figures/figA5_precision.pdf"
[ -f "$OUT/figA2_retest.pdf" ] && cp -p "$OUT/figA2_retest.pdf" "$PAPER/figures/figA6_retest.pdf"
cp -p "$P33F/figA1_calibration.pdf" "$PAPER/figures/figA1_calibration.pdf"
cp -p "$P33F/figA2_paraphrase.pdf"  "$PAPER/figures/figA2_paraphrase.pdf"
cp -p "$P33F/figA3_roles.pdf"       "$PAPER/figures/figA3_roles.pdf"

echo "== 6. the paper's own checks (anonymity of the copied figures included, once the PDF is rebuilt)"
for f in "$PAPER"/figures/*.pdf; do
  if pdftotext "$f" - 2>/dev/null | grep -q -i -E "\bASU\b|\bSol\b|Voyager|asu-rc|Khorami|Gowda"; then
    echo "   IDENTIFYING TEXT in $f" >&2; exit 1
  fi
done
echo "done. Figures: $OUT (captions: $OUT/CAPTIONS.md). Paper: commit and push $PAPER."
