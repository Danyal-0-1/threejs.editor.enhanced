# The paper's results (dev-20261023a, dev-20261210a, dev-20261215a, with Phase 3.3's held-out run)

Everything the paper shows from the experiments, made by `phase4/code/tools/paper_figures_api.py` and copied into `papers/acl2027/` by `phase4/scripts/finalize_paper_results.sh`. Do not edit these files: re-run the script.

**Models:** 10 instruct local checkpoints (Phase 3.3, preregistered) and 31 served models (Phase 4, exploratory); left out of every result: GLM-5.3; left out of the worked-example results only: Muse Spark Open.

## Figures (PDF for the paper; PNG and SVG to look at; captions in `CAPTIONS.md`)

Drawn at the size the paper prints them, so their 7-pt type stays 7 pt. No numbers inside: they are in the tables.

| file | where in the paper |
|---|---|
| `fig_scale.pdf` | Section 5, *Scale does not cure it* (`figure*`, text width) |
| `fig_table_effect.pdf` | Section 5, *Models revert even with the token table* (column width) |
| `fig_examples.pdf` | Section 5, *Worked examples switch sites* (column width) |
| `fig_generation.pdf` | Section 5, *In free generation* (column width) |

## LaTeX tables (`tables/*.tex`: the tabular only; the caption stays in the paper)

| file | where in the paper |
|---|---|
| `tables/tabF1_reversion.tex` | Appendix F |
| `tables/tabF2_rule_effect.tex` | Appendix F |
| `tables/tabF3_adaptation.tex` | Appendix F |
| `tables/tab3_adaptation.tex` | Section 5, Table 3 (column width) |
| `tables/tabF4_generation.tex` | Appendix F |
| `tables/tabG1_served_checks.tex` | Appendix G |
| `tables/tab5_pairs.tex` | Section 5, served models, Table 5 (`table*`) |
| `tables/tabE1_all_models.tex` | Appendix E |
| `tables/tab1_models.tex` | Section 4, Table 1 (column width) |
| `tables/tab2_h4.tex` | Section 5, Table 2 (`table*`) |

## Numbers

- `tables/*.csv` and `*.md`: every number, with its interval (T1-T7, TA1, TA2).
- `papers/acl2027/preamble/numbers.tex`: the numbers the text states, as LaTeX commands (`phase4/scripts/paper_numbers.py` reads T1-T4 from here).
- `PROVENANCE.md`: the inputs (sha256), and every check the script made before drawing.
