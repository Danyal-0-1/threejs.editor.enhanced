#!/usr/bin/env python3
"""paper_figures_api.py — figures and tables for Phase 4's served-model run, beside Phase 3.3.

    python3 tools/paper_figures_api.py --run dev-20261023a [--root DIR] [--phase3-3 DIR] [--out DIR]
    python3 tools/paper_figures_api.py --run dev-20261023a dev-20261210a --out DIR   (several runs)

Phase 4's first development run scored nine models served by the ASU RC API on exactly the cells
of Phase 3.3's held-out run (both grammars x its five held-out lexicons, every site, the same
prompts, settings and seeds). This script puts the two side by side. It reads only exported CSVs:

  * the Phase 4 run's csv/ and the pins it ran with (<root>/model_pins.json);
  * Phase 3.3's held-out run's csv/, restricted to its instruct models: every served model is
    post-trained, so those are the comparable kind.

It draws, one message per figure, at the size the paper prints them (ACL: a column is 7.7 cm wide,
the text block 16.0 cm), with panel letters, two colour-blind-safe groups (local checkpoints,
preregistered: blue circles; served models, exploratory: vermillion squares), and no
numbers or per-model labels inside the plots. Every per-model number is in a table instead
(tables/: CSV + Markdown, and LaTeX for the paper):

  fig_scale         (text width)   reversion with the token table against total parameters; grey lines
                                   join the sizes of one family
  fig_table_effect  (column)       reversion without the table, with a length-matched filler, and with
                                   the table: one thin line per model, a thick line per group's median
  fig_examples      (column)       reversion at 0-32 worked examples (the ladder), the same way
  fig_generation    (column)       free generation (Arm B): sites reached against the familiar spelling
                                   at the sites reached, one point per model

  LaTeX (tables/*.tex, the tabular only; the paper keeps the captions): tab1_models (the groups),
  tab2_h4 (Phase 3.3's H4), tab3_adaptation (Phase 3.3's Kaplan-Meier medians), tab5_pairs (smaller
  vs larger model of one lab, instruct vs thinking: paired intervals), tabE1_all_models, tabF1-F4
  (every model: reversion, rule effect, worked examples, generation), tabG1_served_checks (ties and
  the re-scored sample). The CSV tables T1-T6, TA1 and TA2 keep their format (paper_numbers.py
  reads them); T7_pairs is new.

  REDESIGN (2026-12-15). Until then the script drew one row per model (fig1-fig5, figA1-figA2,
  6.5 inches wide): at 29 and more models those figures were too tall for a page and unreadable
  at column width. The per-model detail moved into the tables, and the figures show the patterns.

Intervals are 95% percentile template-cluster bootstraps with the registered settings (B = 2000,
seed 20261002), drawn exactly as Phase 3.3's paper_figures.py draws them (the same streams), so
Phase 3.3's intervals here equal its own figures'. Before drawing, the script checks every
reversion rate, rule effect, Kaplan-Meier median and Arm B count it recomputes against each run's
own export, and refuses on any mismatch.

STATUS. Phase 4's numbers are DEVELOPMENT results: exploratory, because phase4/PREREGISTRATION.md
was a draft when the run was made. Phase 3.3's are its registered held-out results.

SEVERAL RUNS (2026-12-10). Phase 4's runs score different served models on the same cells, so
`--run A B ...` draws them together as one "Phase 4" group (the second run, dev-20261210a, adds
eleven frontier models).

LEFT OUT. `--exclude M` leaves a served model out of everything (one whose scoring did not finish);
`--exclude-ladder M [M ...] --exclude-ladder-reason "..." ["..." ...]` leaves models out of the
ladder only (Figure 4, Tables 4 and 6), keeping their Arm A and Arm B, with one reason for all or
one reason each: Muse Spark Open's deployment returned no log-probabilities for the first 1,024
tokens of any longer prompt, so its ladder could not be scored (2026-12-10). Every other served model must have scored the ladder on exactly Phase 3.3's
400 sites at every rung, or the script refuses.

KAPLAN-MEIER MEDIANS (deviation D14). A run exported before D14 has floating-point medians; its
corrected medians and intervals are read from <run>/analysis_addenda/km_median_d14/ (made by
phase4/scripts/km_median_d14.py, which first reproduces the exported ones), and the script refuses
if that file is missing. A run exported after D14 is used as exported. Every median is then checked
against an exact recomputation from the site rows.

Output: <run>/analysis_addenda/paper_figures/ for one run; --out for several (nothing is written to
csv/, plots/ or reports/).
"""

from __future__ import annotations

import argparse
import csv
import datetime
import hashlib
import json
import math
import os
import random
import re
import sys
from collections import defaultdict

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.dirname(HERE)
REPO = os.path.dirname(os.path.dirname(CODE))
sys.path.insert(0, CODE)

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.backends.backend_pdf import PdfPages  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.ticker import MultipleLocator  # noqa: E402

import p4  # noqa: E402,F401
from p4.analysis import kstar  # noqa: E402
from p4.governance import registry as R  # noqa: E402
from p4.runtime import config as CFG  # noqa: E402

B, SEED = 2000, 20261002            # the registered bootstrap settings
GRAMMARS = ("dom", "blk")
GLABEL = {"dom": "dom grammar", "blk": "blk grammar"}
GCOL = {"dom": "#000000", "blk": "#8C8C8C"}
GFACE = {"dom": "#000000", "blk": "white"}
GOFF = {"dom": 0.17, "blk": -0.17}  # dom above blk on a shared row
CONDS = ("rule", "norule", "norule_lenmatched")
RUNGS = [0, 1, 2, 4, 8, 16, 32]
WIDE = 6.5
# The paper's sizes (2026-12-15): ACL's column is 7.7 cm wide and its text block 16.0 cm. Figures are
# drawn at the size they are printed, so 7-pt type stays 7 pt (included at \columnwidth or \textwidth).
COL, FULL = 7.7 / 2.54, 16.0 / 2.54
# Two groups, two colours (Okabe-Ito blue and vermillion; the dataviz palette validator passes them for
# colour-blind separation, contrast and lightness), each with its own marker as a second cue.
C33, C4, NEUTRAL = "#0072B2", "#D55E00", "#A6A6A6"
MK33, MK4 = "o", "s"
LAB33 = "local checkpoints (preregistered)"
LAB4 = "served models (exploratory)"
PHASE3_3 = os.path.join(REPO, "phase3_3", "sol_results", "heldout-20261007a")

# registry family -> (display name, Okabe-Ito colour, marker). Phase 3.3's colours are its figures'.
FAM = {
    "qwen2.5-coder": ("Qwen2.5-Coder", "#0072B2", "o"),
    "qwen2.5": ("Qwen2.5", "#56B4E9", "D"),
    "deepseek-coder": ("DeepSeek-Coder", "#D55E00", "s"),
    "llama-3.2": ("Llama-3.2", "#009E73", "^"),
    "olmo-3": ("OLMo 3", "#E69F00", "P"),
    "qwen3-coder": ("Qwen3-Coder", "#CC79A7", "h"),
    "qwen3.5": ("Qwen3.5", "#000000", "*"),
    "gemma-4": ("Gemma 4", "#F0E442", "v"),
    "deepseek-v4": ("DeepSeek-V4.1", "#D55E00", "X"),
    # the frontier run, dev-20261210a (2026-12-10)
    "llama-4": ("Llama 4", "#009E73", "<"),
    "muse": ("Muse", "#009E73", ">"),
    "mistral-large": ("Mistral Large", "#0072B2", "d"),    # not OLMo 3 Think's orange "d"
    "devstral-2": ("Devstral 2", "#E69F00", "8"),
    "gpt-oss": ("gpt-oss", "#56B4E9", "p"),
    "glm-5": ("GLM-5", "#0072B2", "H"),
    "minimax": ("MiniMax", "#CC79A7", "o"),
    "mimo-v2": ("MiMo-V2", "#F0E442", "s"),
    "hy4": ("Hy4", "#D55E00", "D"),
    "beam": ("Beam", "#000000", "^"),
    "inkling": ("Inkling", "#8C8C8C", "v"),
    # the third run, dev-20261215a (2026-12-15); colours and markers are no longer drawn per family
    "qwen3": ("Qwen3", "#56B4E9", "o"),
    "inkling-2": ("Inkling 2", "#8C8C8C", "v"),
    "qwen4": ("Qwen4", "#56B4E9", "o"),
    "starcoder2": ("StarCoder2", "#000000", "o"),   # Phase 3.3's base-only model (the models table)
}
FAM_ORDER = list(FAM)
SERVED_NAMES = {
    "olmo3-7b-instruct": "OLMo 3 7B Instruct",
    "olmo3-32b-instruct": "OLMo 3 32B Instruct",
    "olmo3-32b-think": "OLMo 3 32B Think",
    "qwen3-coder-30b-a3b-instruct": "Qwen3-Coder 30B-A3B Instruct",
    "qwen35-27b": "Qwen3.5 27B",
    "qwen35-122b-a10b": "Qwen3.5 122B-A10B",
    "qwen35-397b-a17b": "Qwen3.5 397B-A17B",
    "gemma4-31b-it": "Gemma 4 31B",
    "deepseek-v4-1-flash": "DeepSeek-V4.1-Flash",
    "mistral-large-4": "Mistral Large 4",
    "mimo-v2-6-pro": "MiMo-V2.6-Pro",
    "muse-spark-open": "Muse Spark Open",
    "hy4": "Hy4",
    "glm-5-3": "GLM-5.3",
    "beam-1-0": "Beam-1.0",
    "minimax-m3": "MiniMax-M3",
    "llama4-maverick-17b": "Llama 4 Maverick",
    "inkling-small": "Inkling-Small",
    "devstral2-123b": "Devstral 2 123B",
    "gpt-oss-120b": "gpt-oss-120b",
    "glm-5-2": "GLM-5.2",
    "glm-5-3-flash": "GLM-5.3-Flash",
    "hy4-flash": "Hy4-Flash",
    "mimo-v2-6-flash": "MiMo-V2.6-Flash",
    "llama4-scout-17b": "Llama 4 Scout",
    "inkling2-mini": "Inkling 2 Mini",
    "inkling2-small": "Inkling 2 Small",
    "qwen3-30b-a3b-instruct-2507": "Qwen3 30B-A3B Instruct",
    "qwen3-30b-a3b-thinking-2507": "Qwen3 30B-A3B Thinking",
    "qwen3-235b-a22b-instruct-2507": "Qwen3 235B-A22B Instruct",
    "qwen3-235b-a22b-thinking-2507": "Qwen3 235B-A22B Thinking",
    "qwen4-35b-a3b": "Qwen4 35B-A3B",
}

plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Liberation Sans", "Nimbus Sans", "DejaVu Sans"],
    "font.size": 7, "axes.titlesize": 7.5, "axes.labelsize": 7, "xtick.labelsize": 6.5,
    "ytick.labelsize": 6.5, "legend.fontsize": 6.5, "legend.handletextpad": 0.4, "legend.columnspacing": 1.2,
    "lines.solid_capstyle": "round", "axes.spines.top": False, "axes.spines.right": False,
    "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6, "axes.grid": True,
    "grid.color": "0.9", "grid.linewidth": 0.5, "axes.axisbelow": True, "savefig.dpi": 300,
    "pdf.fonttype": 42, "svg.fonttype": "none", "legend.frameon": False,
})


# ---------------------------------------------------------------------------
# small helpers
# ---------------------------------------------------------------------------

def die(msg: str):
    raise SystemExit(f"REFUSED: {msg}")


def read_csv(path: str, keep=None) -> list[dict]:
    if not os.path.exists(path):
        die(f"{path} does not exist; run the export first")
    with open(path, encoding="utf-8") as fh:
        rows = csv.DictReader(fh)
        return [r for r in rows if keep is None or keep(r)]


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def num(x) -> float:
    try:
        return float(x)
    except (TypeError, ValueError):
        return math.nan


def S(m: str):
    return R.spec(m)


def served(m: str) -> bool:
    return R.is_api(m)


def name(m: str) -> str:
    s = S(m)
    if s.serving == "api":
        return SERVED_NAMES.get(s.api_model, s.api_model)
    return f"{FAM[s.family][0]} {s.size_b:g}B" + (" Instruct" if s.kind == "instruct" else " base")


def model_key(m: str):
    s = S(m)
    return (served(m), FAM_ORDER.index(s.family), s.size_b, s.api_model)


def fmt(x, d=3) -> str:
    return "" if x is None or not math.isfinite(x) else f"{x:.{d}f}"


def fci(pt, lohi, d=3, sign=False) -> str:
    f = "{:+.%df}" % d if sign else "{:.%df}" % d
    if not math.isfinite(pt):
        return ""
    lo, hi = lohi
    return f"{f.format(pt)} [{f.format(lo) if math.isfinite(lo) else '–'}, {f.format(hi) if math.isfinite(hi) else '–'}]"


def rng_text(vals, d=2) -> str:
    v = [x for x in vals if math.isfinite(x)]
    return f"{min(v):.{d}f}–{max(v):.{d}f}" if v else "–"


# ---------------------------------------------------------------------------
# bootstrap (the draws of Phase 3.3's paper_figures.py and scale_analysis.py)
# ---------------------------------------------------------------------------

_DRAWS: dict[tuple, np.ndarray] = {}


def draws(templates: list[str], key: str) -> np.ndarray:
    k = (tuple(templates), key)
    if k not in _DRAWS:
        rng = random.Random(f"{SEED}/{key}")
        T = len(templates)
        W = np.zeros((B, T))
        for b in range(B):
            for _ in range(T):
                W[b, rng.randrange(T)] += 1
        _DRAWS[k] = W
    return _DRAWS[k]


def interval(boots) -> tuple[float, float]:
    v = np.sort(np.asarray(boots, float))
    v = v[np.isfinite(v)]
    if not v.size:
        return (math.nan, math.nan)
    n = v.size
    return float(v[int(0.025 * (n - 1))]), float(v[int(math.ceil(0.975 * (n - 1)))])


def ratio(numer, denom, W) -> tuple[float, tuple[float, float]]:
    numer, denom = np.asarray(numer, float), np.asarray(denom, float)
    with np.errstate(invalid="ignore", divide="ignore"):
        point = float(numer.sum() / denom.sum()) if denom.sum() else math.nan
        return point, interval((W @ numer) / (W @ denom))


# ---------------------------------------------------------------------------
# layout
# ---------------------------------------------------------------------------

def rows_layout(items):
    """Rows top to bottom: a bold header per phase, then the models by family and size."""
    entries, prev = [], None
    for m in sorted(items, key=model_key):
        head = "Served models (exploratory)" if served(m) else "Local checkpoints (preregistered)"
        if head != prev:
            prev = head
            entries.append((head, None))
        entries.append((name(m), m))
    n = len(entries)
    ypos = {m: n - 1 - i for i, (_, m) in enumerate(entries) if m is not None}
    ticks = [(n - 1 - i, lab, m is None) for i, (lab, m) in enumerate(entries)]
    return ypos, ticks


def style_rows(ax, ticks, labels=True):
    ax.set_yticks([y for y, _, _ in ticks])
    ax.set_yticklabels([lab for _, lab, _ in ticks])
    if labels:
        for t, (_, _, head) in zip(ax.get_yticklabels(), ticks):
            if head:
                t.set_fontweight("bold")
    else:
        ax.tick_params(axis="y", labelleft=False)
    ax.tick_params(axis="y", length=0)
    ax.set_ylim(-0.7, len(ticks) - 0.3)
    ax.grid(axis="y", visible=False)
    heads = [y for y, _, h in ticks if h]
    for k, top in enumerate(heads):
        bottom = (heads[k + 1] + 1) if k + 1 < len(heads) else 0
        if k % 2:
            ax.axhspan(bottom - 0.5, top + 0.5, color="0.955", lw=0, zorder=0)


def letter(ax, ch, desc=""):
    ax.set_title(ch, loc="left", fontweight="bold", fontsize=9)
    if desc:
        ax.set_title(desc, loc="center")


def hbar(ax, y, lo, hi, color, lw=1.0, z=2):
    if math.isfinite(lo) and math.isfinite(hi):
        ax.plot([lo, hi], [y, y], color=color, lw=lw, solid_capstyle="butt", zorder=z)


def dot(ax, x, y, marker="o", color="black", face=None, ms=3.8, mew=0.9, z=3, edge=None):
    ax.plot(x, y, marker=marker, color=color, mfc=color if face is None else face,
            mec=edge or color, mew=mew, ms=ms, ls="none", zorder=z)


def handle(label, marker="o", color="black", face=None, ls="none", ms=4, lw=1.0, edge=None):
    return Line2D([], [], marker=marker, color=color, mfc=color if face is None else face,
                  mec=edge or color, ls=ls, ms=ms, lw=lw, label=label)


def grammar_handles():
    return [handle("dom grammar", color=GCOL["dom"], face=GFACE["dom"]),
            handle("blk grammar", color=GCOL["blk"], face=GFACE["blk"])]


def edge_of(fam):
    return "black" if FAM[fam][1] == "#F0E442" else None


def log2_axis(ax, lo=0.5, hi=32):
    ax.set_xscale("log", base=2)
    ticks = [t for t in (0.5, 1, 2, 4, 8, 16, 32) if lo <= t <= hi]
    ax.set_xticks(ticks)
    ax.set_xticklabels([f"{t:g}" for t in ticks])
    ax.minorticks_off()


def rung_axis(ax):
    ax.set_xscale("symlog", linthresh=1, linscale=0.6)
    ax.set_xticks(RUNGS)
    ax.set_xticklabels([str(t) for t in RUNGS])
    ax.minorticks_off()
    ax.set_xlim(0, 32)


def save(fig, out, name_, made, book):
    for ext in ("pdf", "png", "svg"):
        fig.savefig(os.path.join(out, f"{name_}.{ext}"))
    book.savefig(fig)
    plt.close(fig)
    made.append(name_)


def write_table(out, name_, rows, cols, title, note=""):
    with open(os.path.join(out, "tables", f"{name_}.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    md = [f"# {title}", ""] + ([note, ""] if note else [])
    md += ["| " + " | ".join(c.replace("|", "\\|") for c in cols) + " |", "|" + "|".join("---" for _ in cols) + "|"]
    md += ["| " + " | ".join(str(r.get(c, "")).replace("|", "\\|") for c in cols) + " |" for r in rows]
    with open(os.path.join(out, "tables", f"{name_}.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(md) + "\n")


# ---------------------------------------------------------------------------
# reading one run
# ---------------------------------------------------------------------------

class Run:
    """The exported tables of one or several runs (on the same cells), for the models kept."""

    def __init__(self, rd, keep_model, label: str, keep_ladder=lambda m: True):
        self.rds = [rd] if isinstance(rd, str) else list(rd)
        self.label = label
        self.inputs = {}
        self.d14 = []                                     # runs whose medians came from the D14 addendum
        fields = ("model", "family", "lexicon", "template", "site_id", "stratum", "condition",
                  "m_seq", "tie", "n_tok_correct", "n_tok_competitor", "model_revision", "tokenizer_id")
        self.arm = [{k: r[k] for k in fields} for r in self.csv("arm_a_long")
                    if r["status"] == "ok" and keep_model(r["model"])]
        self.models = sorted({r["model"] for r in self.arm}, key=model_key)
        self.rule_effect = [r for r in self.csv("rule_effect") if keep_model(r["model"])]
        # the ladder (k*, Figure 4, Tables 4 and 6): models left out of it alone (--exclude-ladder) drop here
        self.kstar = [r for r in self.csv("kstar_survival", patch=self._d14)
                      if keep_model(r.get("model", "")) and keep_ladder(r.get("model", ""))]
        self.gens = [r for r in self.csv("arm_b_generations") if keep_model(r["model"])]
        self.hurdle = [r for r in self.csv("arm_b_hurdle")
                       if r.get("record_type") == "hurdle" and keep_model(r["model"])]
        self.ladder = [{k: r[k] for k in ("model", "family", "template", "site_id", "rung", "m_seq")}
                       for r in self.csv("extinction_rung_long")
                       if r["status"] == "ok" and r["kind"] == "ladder" and keep_model(r["model"])
                       and keep_ladder(r["model"])]

    def csv(self, name_, patch=None):
        rows = []
        for rd in self.rds:
            p = os.path.join(rd, "csv", f"{name_}.csv")
            tag = self.label if len(self.rds) == 1 else f"{self.label} {os.path.basename(rd)}"
            self.inputs[f"{tag}: csv/{name_}.csv"] = sha256_file(p) if os.path.exists(p) else "missing"
            got = read_csv(p)
            rows += patch(rd, got) if patch else got
        return rows

    def _d14(self, rd, rows):
        """D14: corrected medians for a run exported before the correction (see the docstring)."""
        p = os.path.join(rd, "analysis_addenda", "km_median_d14", "km_medians_d14.csv")
        summ = [r for r in rows if r.get("record_type") == "km_summary"]
        sites = defaultdict(list)
        for r in rows:
            if r.get("record_type") == "site" and r.get("status") == "ok" and r.get("already_correct") == "False":
                sites[(r["model"], r["family"])].append(r)
        exact = all(_km_exact_matches(sites[(r["model"], r["family"])], r) for r in summ
                    if r.get("population") == "INITIALLY_WRONG")
        if exact:
            return rows                                   # exported with D14's exact computation
        if not os.path.exists(p):
            die(f"{rd}: its Kaplan-Meier medians predate D14 and there is no {p}; run "
                f"phase4/scripts/km_median_d14.py --run-dir {rd} first")
        self.inputs[f"{self.label} {os.path.basename(rd)}: km_median_d14/km_medians_d14.csv"] = sha256_file(p)
        fix = {(r["model"], r["family"], r["population"]): r for r in read_csv(p)}
        for r in summ:
            f = fix[(r["model"], r["family"], r["population"])]
            if f["km_median_exported"] != r["km_median"]:
                die(f"{rd}: the D14 addendum does not start from this export ({r['model']} {r['family']})")
            r["km_median_exported"] = r["km_median"]
            r["km_median"], r["ci_lo"], r["ci_hi"] = f["km_median_d14"], f["ci_lo_d14"], f["ci_hi_d14"]
        self.d14.append(os.path.basename(rd))
        return rows


def _km_exact_matches(rows, summ) -> bool:
    times = [float(r["top_rung"]) if r["censored"] == "True" else float(r["k_star"]) for r in rows]
    m = kstar.kaplan_meier(times, [r["censored"] == "False" for r in rows], population="x").median
    ref = num(summ["km_median"])
    return (m is None and not math.isfinite(ref)) or (m is not None and abs(m - ref) < 1e-4)


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--run", required=True, nargs="+", help="one or more Phase 4 runs on the same cells")
    ap.add_argument("--root", default=None, help="results root (default: P4_RESULTS_ROOT)")
    ap.add_argument("--phase3-3", default=PHASE3_3, help="Phase 3.3's held-out run folder")
    ap.add_argument("--out", default=None)
    ap.add_argument("--exclude", nargs="*", default=[],
                    help="served models to leave out, e.g. one whose scoring did not finish (recorded in PROVENANCE.md)")
    ap.add_argument("--exclude-ladder", nargs="*", default=[],
                    help="served models left out of the ladder results only (Figure 4, Tables 4 and 6): one whose "
                         "ladder could not be scored. Their Arm A and Arm B results stay")
    ap.add_argument("--exclude-ladder-reason", nargs="+", default=[],
                    help="why (written to PROVENANCE.md, the captions and the table notes): one reason for "
                         "all of them, or one per model in the order of --exclude-ladder")
    a = ap.parse_args(argv)
    if a.exclude_ladder and not a.exclude_ladder_reason:
        die("--exclude-ladder needs --exclude-ladder-reason")
    if len(a.exclude_ladder_reason) not in (0, 1, len(a.exclude_ladder)):
        die(f"--exclude-ladder-reason: give one reason, or one for each of the {len(a.exclude_ladder)} models")
    why_ladder = {m: a.exclude_ladder_reason[0 if len(a.exclude_ladder_reason) == 1 else i]
                  for i, m in enumerate(a.exclude_ladder)}

    def ladder_left_out(show):
        """The models left out of the ladder, each with its reason: 'A (why)', 'A (why a); B (why b)',
        or 'A, B (why)' when they share one."""
        by_why = defaultdict(list)
        for m in a.exclude_ladder:
            by_why[why_ladder[m]].append(show(m))
        return "; ".join(f"{', '.join(ms)} ({w})" for w, ms in by_why.items())
    root = a.root or CFG.results_root()
    rds = [os.path.join(root, r) for r in a.run]
    rd = rds[0]
    if len(rds) > 1 and not a.out:
        die("several runs: say where the figures go (--out DIR)")
    out = a.out or os.path.join(rd, "analysis_addenda", "paper_figures")
    runs_label = ", ".join(a.run)
    os.makedirs(os.path.join(out, "tables"), exist_ok=True)
    made, checks, captions = [], [], {}
    book = PdfPages(os.path.join(out, "ALL_FIGURES.pdf"))

    p4run = Run(rds, lambda m: served(m) and m not in a.exclude, "Phase 4",
                keep_ladder=lambda m: m not in a.exclude_ladder)
    p33 = Run(a.phase3_3, lambda m: m in R.REGISTRY and S(m).kind == "instruct" and not served(m), "Phase 3.3")
    if not p4run.models:
        die(f"no served model has Arm A rows in {rd}")
    cfg4s = {os.path.basename(x): json.load(open(os.path.join(x, "manifests", "run_config.json")))["config"]
             for x in rds}
    pp = os.path.join(root, "model_pins.json")
    pins = json.load(open(pp))["pins"] if os.path.exists(pp) else {}
    runs = (p33, p4run)
    models = sorted(p33.models + p4run.models, key=model_key)

    # every served model must cover every site (a model whose scoring stopped part-way is refused,
    # unless it is left out with --exclude)
    for g in GRAMMARS:
        full = {r["site_id"] for r in p33.arm if r["family"] == g}
        for m_ in p4run.models:
            got = {r["site_id"] for r in p4run.arm if r["model"] == m_ and r["family"] == g and r["condition"] == "rule"}
            if got != full:
                die(f"{m_} covers {len(got)} of {len(full)} {g} sites: finish its run, or leave it out with --exclude {m_}")
    if a.exclude:
        checks.append(f"left out on request (--exclude): {', '.join(a.exclude)}")
    # every served model kept in the ladder must have scored the ladder on exactly Phase 3.3's sites,
    # at every rung (a model whose ladder stopped part-way is refused, unless --exclude-ladder)
    for x in a.exclude_ladder:
        if x not in p4run.models:
            die(f"--exclude-ladder {x}: not a served model of {runs_label}")
    lad3 = defaultdict(set)
    for r in p33.ladder:
        lad3[(r["family"], int(r["rung"]))].add(r["site_id"])
    lad4 = defaultdict(set)
    for r in p4run.ladder:
        lad4[(r["model"], r["family"], int(r["rung"]))].add(r["site_id"])
    for m_ in p4run.models:
        if m_ in a.exclude_ladder:
            continue
        for (g, k), want in lad3.items():
            got = lad4.get((m_, g, k), set())
            if got != want:
                die(f"{m_}: its ladder covers {len(got)} of Phase 3.3's {len(want)} {g} sites at {k} examples: "
                    f"finish it, or leave it out of the ladder with --exclude-ladder {m_}")
    checks.append(f"every served model in the ladder scored Phase 3.3's ladder sites at every rung "
                  f"({len({s for v in lad3.values() for s in v})} sites over both grammars)")
    if a.exclude_ladder:
        checks.append(f"left out of the ladder only (--exclude-ladder): {ladder_left_out(lambda m: m)}")
    # the same cells: both runs' sites per grammar must be identical
    for g in GRAMMARS:
        s3 = {r["site_id"] for r in p33.arm if r["family"] == g}
        s4 = {r["site_id"] for r in p4run.arm if r["family"] == g}
        if s3 != s4:
            die(f"{g}: the two runs scored different sites ({len(s3 ^ s4)} differ)")
    tpl = {g: sorted({r["template"] for r in p4run.arm if r["family"] == g}) for g in GRAMMARS}
    tix = {g: {t: i for i, t in enumerate(tpl[g])} for g in GRAMMARS}
    lexicons = {g: sorted({r["lexicon"] for r in p4run.arm if r["family"] == g}) for g in GRAMMARS}
    n_sites = {g: len({r["site_id"] for r in p4run.arm if r["family"] == g}) for g in GRAMMARS}
    checks.append(f"both runs scored the same {n_sites['dom']} dom and {n_sites['blk']} blk sites, on "
                  f"{len(tpl['dom'])} and {len(tpl['blk'])} templates and the lexicons "
                  f"{', '.join(lexicons['dom'])}")

    # =========================================================================
    # Arm A: per-template counts for every model x grammar x condition
    # =========================================================================
    site = defaultdict(dict)
    where, stratum_of, lexicon_of, single = {}, {}, {}, {}
    for run in runs:
        for r in run.arm:
            site[(r["model"], r["family"], r["site_id"])][r["condition"]] = float(r["m_seq"])
            where[(r["family"], r["site_id"])] = tix[r["family"]][r["template"]]
            stratum_of[(r["family"], r["site_id"])] = r["stratum"]
            lexicon_of[(r["family"], r["site_id"])] = r["lexicon"]
            single[(r["model"], r["family"], r["site_id"], r["condition"])] = (
                r["n_tok_correct"] == "1" and r["n_tok_competitor"] == "1")
    acc: dict[tuple, np.ndarray] = {}

    def bump(key, g, i, v):
        if key not in acc:
            acc[key] = np.zeros(len(tpl[g]))
        acc[key][i] += v

    for (m, g, sid), c in site.items():
        i = where[(g, sid)]
        for cond, v in c.items():
            bump((m, g, cond, "n"), g, i, 1)
            bump((m, g, cond, "rev"), g, i, v < 0)
            bump((m, g, cond, "tie"), g, i, v == 0)
            bump((m, g, cond, "near"), g, i, abs(v) < 0.125)
        for ctl in ("norule", "norule_lenmatched"):
            if "rule" in c and ctl in c:
                lx = lexicon_of[(g, sid)]
                bump((m, g, ctl, lx, "eff"), g, i, c["rule"] - c[ctl])
                bump((m, g, ctl, lx, "pairs"), g, i, 1)

    def W_rev(g):
        return draws(tpl[g], f"{g}/reversion/instruct")       # Phase 3.3's stream for instruct models

    rate = {(m, g, c): ratio(acc[(m, g, c, "rev")], acc[(m, g, c, "n")], W_rev(g))
            for m in models for g in GRAMMARS for c in CONDS}

    def lexicon_mean(m, g, ctl):
        W = W_rev(g)
        pts, boots = [], []
        for lx in lexicons[g]:
            e, p = acc[(m, g, ctl, lx, "eff")], acc[(m, g, ctl, lx, "pairs")]
            pts.append(e.sum() / p.sum())
            with np.errstate(invalid="ignore", divide="ignore"):
                boots.append((W @ e) / (W @ p))
        return float(np.mean(pts)), interval(np.mean(boots, axis=0))

    effect = {(m, g, c): lexicon_mean(m, g, c)
              for m in models for g in GRAMMARS for c in ("norule", "norule_lenmatched")}

    # checks against each run's own export
    for run in runs:
        n_re = n_rv = 0
        rev_cell = defaultdict(lambda: [0, 0])
        for (m, g, sid), c in site.items():
            if m in run.models and "rule" in c:
                for st in ("ALL", stratum_of[(g, sid)]):
                    cell_ = rev_cell[(m, g, lexicon_of[(g, sid)], st)]
                    cell_[0] += 1
                    cell_[1] += c["rule"] < 0
        for r in run.rule_effect:
            if r["record_type"] == "rule_effect" and r["stratum"] == "ALL":
                key = (r["model"], r["family"], r["control"], r["lexicon"])
                mine = acc[key + ("eff",)].sum() / acc[key + ("pairs",)].sum()
                if abs(mine - num(r["mean_rule_effect"])) > 1e-5:
                    die(f"{run.label} rule effect {key}: {mine:.6f} != exported {r['mean_rule_effect']}")
                n_re += 1
            if r["record_type"] == "reversion" and r["condition"] == "rule":
                n_, k_ = rev_cell[(r["model"], r["family"], r["lexicon"], r["stratum"])]
                if n_ != int(r["n_rows"]) or abs(k_ / n_ - num(r["reversion_rate"])) > 1e-5:
                    die(f"{run.label} reversion {r['model']} {r['family']} {r['lexicon']} {r['stratum']}: "
                        f"{k_}/{n_} != exported {r['reversion_rate']} of {r['n_rows']}")
                n_rv += 1
        if not n_re or not n_rv:
            die(f"{run.label}: no rule-effect or reversion records to check against")
        checks.append(f"{run.label}: the per-lexicon mean rule effect equals the export in all {n_re} "
                      f"model x grammar x lexicon x control cells, and the reversion counts and rates in "
                      f"all {n_rv} model x grammar x lexicon x role cells")

    # =========================================================================
    # Table 1: the models
    # =========================================================================
    t1 = []
    for m in models:
        s = S(m)
        rev = next(r["model_revision"] for run in runs for r in run.arm if r["model"] == m)
        tok = next(r["tokenizer_id"] for run in runs for r in run.arm if r["model"] == m)
        t1.append({"phase": "4" if served(m) else "3.3", "model": name(m), "id": m,
                   "family": FAM[s.family][0], "parameters_B": f"{s.size_b:g}",
                   "active_B": "" if s.active_b is None else f"{s.active_b:g}",
                   "served_precision": s.quantization if served(m) else "bf16 + fp32 head",
                   "revision_or_deployment": rev, "tokenizer_id": tok,
                   "pinned_utc": pins.get(m, {}).get("pinned_utc", "") if served(m) else ""})
    write_table(out, "T1_models", t1, ["phase", "model", "id", "family", "parameters_B", "active_B",
                                       "served_precision", "revision_or_deployment", "tokenizer_id",
                                       "pinned_utc"],
                "Table 1. The models",
                "Phase 3.3: its 10 instruct models (base models are not comparable: every served model is "
                f"post-trained). Phase 4: the {len(p4run.models)} served models, pinned to the deployment that answered. "
                "Sizes are total parameters; active_B is a mixture of experts' active parameters.")

    # =========================================================================
    # Tables 2 and 3 (CSV): reversion and the rule effect, per model (their format is unchanged:
    # phase4/scripts/paper_numbers.py reads them)
    # =========================================================================
    t2 = []
    for m in models:
        for g in GRAMMARS:
            for c in CONDS:
                pt, ci = rate[(m, g, c)]
                t2.append({"phase": "4" if served(m) else "3.3", "model": name(m), "grammar": g,
                           "condition": c, "sites": int(acc[(m, g, c, "n")].sum()),
                           "reverted": int(acc[(m, g, c, "rev")].sum()),
                           "ties": int(acc[(m, g, c, "tie")].sum()),
                           "reversion_rate": fmt(pt), "ci95": fci(pt, ci)})
    write_table(out, "T2_reversion", t2, ["phase", "model", "grammar", "condition", "sites", "reverted",
                                          "ties", "reversion_rate", "ci95"],
                "Table 2. Reversion: the share of sites where the familiar spelling scores higher (M < 0)",
                "A tie (M = 0) is not a reversion, as in Phase 3.3. 95% template-cluster bootstrap, B = 2000.")
    r4 = {g: [rate[(m, g, "rule")][0] for m in p4run.models] for g in GRAMMARS}
    r3 = {g: [rate[(m, g, "rule")][0] for m in p33.models] for g in GRAMMARS}
    t3 = []
    for m in models:
        for g in GRAMMARS:
            for ctl in ("norule", "norule_lenmatched"):
                pt, ci = effect[(m, g, ctl)]
                t3.append({"phase": "4" if served(m) else "3.3", "model": name(m), "grammar": g,
                           "control": ctl, "mean_rule_effect": fmt(pt), "ci95": fci(pt, ci, sign=True),
                           "excludes_zero": str(ci[0] > 0 or ci[1] < 0)})
    write_table(out, "T3_rule_effect", t3, ["phase", "model", "grammar", "control", "mean_rule_effect",
                                            "ci95", "excludes_zero"],
                "Table 3. Rule effect: M(table) − M(control), the mean over lexicons of each lexicon's mean",
                "Positive = the table moves the margin toward the correct spelling. 95% template-cluster "
                "bootstrap (the same resample applied to every lexicon), B = 2000.")
    e_all = {g: [effect[(m, g, "norule")][0] for m in models] for g in GRAMMARS}
    pos_all = sum(1 for m in models for g in GRAMMARS if effect[(m, g, "norule")][1][0] > 0)

    def style(m):
        return (C4, MK4) if served(m) else (C33, MK33)

    def prng(vals):
        v = [x for x in vals if math.isfinite(x)]
        return f"{100 * min(v):.0f}–{100 * max(v):.0f}%" if v else "–"

    def group_handles(line=False):
        return [Line2D([], [], color=c, marker=mk, ls="-" if line else "none", lw=1.6, mfc=c, mec="white",
                       mew=0.4, ms=4.2, label=lab) for c, mk, lab in ((C33, MK33, LAB33), (C4, MK4, LAB4))]

    def panel(ax, ch, desc=""):
        ax.set_title(ch, loc="left", fontweight="bold", fontsize=8)
        if desc:
            ax.set_title(desc, loc="center", fontsize=7)

    def median_of(ms, f):
        v = [f(m) for m in ms]
        v = [x for x in v if math.isfinite(x)]
        return float(np.median(v)) if v else math.nan

    groups = ((p33.models, C33, MK33), (p4run.models, C4, MK4))

    # =========================================================================
    # Figure "scale" (text width): reversion with the token table against total parameters
    # =========================================================================
    def variant(m):
        return "think" if "think" in (S(m).api_model or "") else "instruct"

    fam_lines = defaultdict(list)
    for m in models:
        fam_lines[(S(m).family, variant(m), served(m))].append(m)
    fam_lines = [sorted(v, key=lambda m: S(m).size_b) for v in fam_lines.values()
                 if len({S(m).size_b for m in v}) > 1]
    vals = [100 * v for m in models for g in GRAMMARS for v in rate[(m, g, "rule")][1] if math.isfinite(v)]
    ylo, yhi = 5 * math.floor(min(vals) / 5), 5 * math.ceil(max(vals) / 5)
    fig, axes = plt.subplots(1, 2, figsize=(FULL, 2.45), layout="constrained", sharey=True)
    for k, g in enumerate(GRAMMARS):
        ax = axes[k]
        for ms_ in fam_lines:
            ax.plot([S(m).size_b for m in ms_], [100 * rate[(m, g, "rule")][0] for m in ms_],
                    color=NEUTRAL, lw=0.8, zorder=1)
        for m in models:
            col, mk = style(m)
            pt, (lo, hi) = rate[(m, g, "rule")]
            x = S(m).size_b
            ax.plot([x, x], [100 * lo, 100 * hi], color=col, lw=0.6, alpha=0.5, zorder=2)
            ax.plot(x, 100 * pt, marker=mk, ms=4.4 if mk == "o" else 4.0, mfc=col, mec="white", mew=0.5,
                    ls="none", zorder=3)
        ax.set_xscale("log")
        ax.set_xlim(0.33, 1600)
        ax.set_xticks([0.5, 1, 3, 10, 30, 100, 300, 1000])
        ax.set_xticklabels(["0.5B", "1B", "3B", "10B", "30B", "100B", "300B", "1T"])
        ax.minorticks_off()
        ax.set_ylim(ylo, yhi)
        ax.yaxis.set_major_locator(MultipleLocator(5))
        ax.set_xlabel("total parameters (log scale)")
        panel(ax, "ab"[k], GLABEL[g])
    axes[0].set_ylabel("sites reverting with the token table (%)")
    fig.legend(handles=group_handles() + [Line2D([], [], color=NEUTRAL, lw=0.8, label="sizes of one model family")],
               loc="outside upper center", ncol=3)
    save(fig, out, "fig_scale", made, book)
    pairs_drawn = "; ".join(" → ".join(f"{name(m)}" for m in ms_) for ms_ in fam_lines)
    captions["fig_scale"] = (
        "**Larger models revert as often as small ones.** Share of decision sites where the familiar spelling "
        "scores higher than the correct one (M < 0) with the token table in the prompt, against total parameters "
        f"(log scale), for all {len(models)} post-trained (instruct or thinking) models: {len(p33.models)} local instruct checkpoints scored with an fp32 "
        f"output layer (preregistered, blue circles) and {len(p4run.models)} served models scored through an API "
        "(exploratory, vermillion squares). (a) dom, (b) blk grammar. Vertical bars: 95% template-cluster bootstrap intervals. Grey lines "
        "join the sizes of one model family (the same post-training variant). With the table: "
        f"local dom {prng(r3['dom'])}, blk {prng(r3['blk'])}; served dom {prng(r4['dom'])}, "
        f"blk {prng(r4['blk'])} (Table F1). Mixtures of experts are plotted at their total parameters "
        "(active parameters: Table E1). Sizes were not assigned at random, so this is an association; the "
        "served models also differ in precision and serving (Appendix G).")
    checks.append(f"figure 'scale': {len(fam_lines)} family lines drawn ({pairs_drawn})")

    # =========================================================================
    # Figure "table effect" (column width): reversion under the three prompts, one line per model
    # =========================================================================
    SLOPE = ("norule", "norule_lenmatched", "rule")
    fig, axes = plt.subplots(1, 2, figsize=(COL, 2.3), layout="constrained", sharey=True)
    vals = [100 * rate[(m, g, c)][0] for m in models for g in GRAMMARS for c in SLOPE]
    for k, g in enumerate(GRAMMARS):
        ax = axes[k]
        for m in models:
            col, _ = style(m)
            ax.plot(range(3), [100 * rate[(m, g, c)][0] for c in SLOPE], color=col, lw=0.45, alpha=0.35, zorder=2)
        for ms_, col, mk in groups:
            ax.plot(range(3), [100 * median_of(ms_, lambda m: rate[(m, g, c)][0]) for c in SLOPE],
                    color=col, lw=1.6, marker=mk, ms=3.8, mfc=col, mec="white", mew=0.4, zorder=4)
        ax.set_xticks(range(3))
        ax.set_xticklabels(["no\ntable", "length-\nmatched", "token\ntable"])
        ax.set_xlim(-0.3, 2.3)
        ax.set_ylim(5 * math.floor(min(vals) / 5), 5 * math.ceil(max(vals) / 5))
        ax.yaxis.set_major_locator(MultipleLocator(5))
        ax.grid(axis="x", visible=False)
        panel(ax, "ab"[k], GLABEL[g])
    axes[0].set_ylabel("sites reverting (%)")
    fig.legend(handles=[Line2D([], [], color=C33, marker=MK33, lw=1.6, ms=3.8, mec="white", mew=0.4,
                               label="local checkpoints"),
                        Line2D([], [], color=C4, marker=MK4, lw=1.6, ms=3.8, mec="white", mew=0.4,
                               label="served models")], loc="outside upper center", ncol=2)
    save(fig, out, "fig_table_effect", made, book)
    med_drop = {g: median_of(models, lambda m: rate[(m, g, "norule")][0] - rate[(m, g, "rule")][0]) for g in GRAMMARS}
    down = {g: sum(1 for m in models if rate[(m, g, "rule")][0] < rate[(m, g, "norule")][0]) for g in GRAMMARS}
    captions["fig_table_effect"] = (
        "**The token table lowers reversion in almost every model, but only a little.** Share of sites reverting "
        "(M < 0) without the table, with a length-matched filler of the same length, and with the token table; "
        f"(a) dom, (b) blk. Thin lines: one model each ({len(models)}); thick lines: the median model of each group "
        "(blue: local checkpoints, preregistered; vermillion: served models, exploratory). The table lowers reversion in "
        f"{down['dom']} of {len(models)} models for dom and {down['blk']} for blk; the median drop is "
        f"{100 * med_drop['dom']:.1f} points (dom) and {100 * med_drop['blk']:.1f} (blk). A filler of the same "
        "length does not lower it, so the drop comes from the table's content. In the registered metric (the mean change in M), "
        f"the table's effect is {rng_text(e_all['dom'])} nats for dom and {rng_text(e_all['blk'])} for blk, with "
        f"an interval above zero in {pos_all} of {2 * len(models)} model × grammar groups (Table F2).")

    # =========================================================================
    # Kaplan-Meier medians (the registered endpoint k*): exact checks, then Table 4 (CSV)
    # =========================================================================
    def te(rs):
        return ([float(r["top_rung"]) if r["censored"] == "True" else float(r["k_star"]) for r in rs],
                [r["censored"] == "False" for r in rs])

    sites_k, kms = defaultdict(list), {}
    for run in runs:
        for r in run.kstar:
            if r["record_type"] == "site" and r["status"] == "ok" and r["already_correct"] == "False":
                sites_k[(r["model"], r["family"])].append(r)
            if r["record_type"] == "km_summary" and r["population"] == "INITIALLY_WRONG":
                kms[(r["model"], r["family"])] = r
    for key, fr in kms.items():
        km = kstar.kaplan_meier(*te(sites_k[key]), population="INITIALLY_WRONG")
        ref = num(fr["km_median"])
        if not ((km.median is None and not math.isfinite(ref)) or
                (km.median is not None and abs(km.median - ref) < 1e-4)):
            die(f"KM median {key}: {km.median} != exported {fr['km_median']}")
    checks.append(f"Kaplan-Meier medians recomputed EXACTLY from the site rows equal each run's median in all "
                  f"{len(kms)} model x grammar groups (as exported, or as corrected by D14 for "
                  f"{', '.join(p33.d14 + p4run.d14) or 'no run'})")
    t4 = []
    for m in models:
        for g in GRAMMARS:
            r = kms.get((m, g), {})
            t4.append({"phase": "4" if served(m) else "3.3", "model": name(m), "grammar": g,
                       "initially_wrong": r.get("n", ""), "switched": r.get("n_events", ""),
                       "never_switched": r.get("n_censored", ""),
                       "km_median": "not measured" if m in a.exclude_ladder else r.get("km_median", ""),
                       "ci95": f"[{r.get('ci_lo', '')}, {r.get('ci_hi', '')}]" if r else ""})
    not_measured = f" Not measured: {ladder_left_out(name)}." if a.exclude_ladder else ""
    write_table(out, "T4_adaptation", t4, ["phase", "model", "grammar", "initially_wrong", "switched",
                                           "never_switched", "km_median", "ci95"],
                "Table 4. Worked examples to switch: Kaplan-Meier median over sites wrong with none",
                "Exported by each run (csv/kstar_survival.csv). 'Never switched' = censored at 32 examples."
                + not_measured)
    med4 = {g: [num(kms[(m, g)]["km_median"]) for m in p4run.models if (m, g) in kms] for g in GRAMMARS}
    med3 = {g: [num(kms[(m, g)]["km_median"]) for m in p33.models if (m, g) in kms] for g in GRAMMARS}

    # =========================================================================
    # Table 6 (CSV) and Figure "examples" (column width): reversion at each number of worked examples
    # =========================================================================
    lad = defaultdict(lambda: np.zeros(0))
    for run in runs:
        for r in run.ladder:
            g, i = r["family"], tix[r["family"]][r["template"]]
            for what, v in (("n", 1), ("rev", float(r["m_seq"]) < 0)):
                key = (r["model"], g, int(r["rung"]), what)
                if not lad[key].size:
                    lad[key] = np.zeros(len(tpl[g]))
                lad[key][i] += v
    lrate = {}
    for m in models:
        for g in GRAMMARS:
            for k in RUNGS:
                n_, v = lad[(m, g, k, "n")], lad[(m, g, k, "rev")]
                lrate[(m, g, k)] = (ratio(v, n_, draws(tpl[g], f"{g}/ladder/{k}")) if n_.size and n_.sum()
                                    else (math.nan, (math.nan, math.nan)))
    t6 = []
    for m in models:
        for g in GRAMMARS:
            row = {"phase": "4" if served(m) else "3.3", "model": name(m), "grammar": g}
            for k in RUNGS:
                row[f"k{k}"] = "not measured" if m in a.exclude_ladder else fci(*lrate[(m, g, k)])
            row["sites"] = int(lad[(m, g, 0, "n")].sum()) if lad[(m, g, 0, "n")].size else 0
            t6.append(row)
    write_table(out, "T6_ladder", t6, ["phase", "model", "grammar", "sites"] + [f"k{k}" for k in RUNGS],
                "Table 6. Reversion at each number of worked examples (the ladder, with the token table)",
                "The same 400 sites per model at every rung (k = examples in the prompt). 95% template-cluster "
                "bootstrap, B = 2000 (stream `<grammar>/ladder/<k>`). Arm B shows the model 4 examples, so "
                "compare its reversion given reach with k4." + not_measured)
    lad_models = [m for m in models if m not in a.exclude_ladder and math.isfinite(lrate[(m, "dom", 0)][0])]
    fig, axes = plt.subplots(1, 2, figsize=(COL, 2.3), layout="constrained", sharey=True)
    for k_, g in enumerate(GRAMMARS):
        ax = axes[k_]
        for m in lad_models:
            col, _ = style(m)
            ax.plot(RUNGS, [100 * lrate[(m, g, k)][0] for k in RUNGS], color=col, lw=0.45, alpha=0.35, zorder=2)
        for ms_, col, mk in groups:
            sel = [m for m in ms_ if m in lad_models]
            ax.plot(RUNGS, [100 * median_of(sel, lambda m: lrate[(m, g, k)][0]) for k in RUNGS], color=col,
                    lw=1.6, marker=mk, ms=3.4, mfc=col, mec="white", mew=0.4, zorder=4)
        rung_axis(ax)
        ax.set_ylim(0, None)
        panel(ax, "ab"[k_], GLABEL[g])
    fig.supxlabel("worked examples in the prompt", fontsize=7)
    axes[0].set_ylabel("sites reverting (%)")
    fig.legend(handles=[Line2D([], [], color=C33, marker=MK33, lw=1.6, ms=3.4, mec="white", mew=0.4,
                               label="local checkpoints"),
                        Line2D([], [], color=C4, marker=MK4, lw=1.6, ms=3.4, mec="white", mew=0.4,
                               label="served models")], loc="outside upper center", ncol=2)
    save(fig, out, "fig_examples", made, book)
    at = {(g, k): median_of(lad_models, lambda m: lrate[(m, g, k)][0]) for g in GRAMMARS for k in (0, 32)}
    clipped = [f"{name(m)} {g}" for m in models for g in GRAMMARS
               if (m, g) in kms and 0 <= num(kms[(m, g)]["km_median"]) < 0.5]
    captions["fig_examples"] = (
        "**Worked examples lower reversion steadily, but 32 do not remove it.** Share of the same 400 sites per "
        "model reverting (M < 0) with the token table and 0, 1, 2, 4, 8, 16 or 32 leak-free worked examples in "
        f"the target lexicon; (a) dom, (b) blk. Thin lines: one model each ({len(lad_models)}); thick lines: the "
        "median model of each group (blue: local checkpoints, preregistered; vermillion: served models, exploratory). The "
        f"median model goes from {100 * at[('dom', 0)]:.0f}% to {100 * at[('dom', 32)]:.0f}% (dom) and from "
        f"{100 * at[('blk', 0)]:.0f}% to {100 * at[('blk', 32)]:.0f}% (blk). The registered endpoint, the "
        "Kaplan–Meier median number of examples until a site first switches, is in Table 3 (local checkpoints) and "
        f"Table F3 (all models): local dom {rng_text(med3['dom'], 1)}, blk {rng_text(med3['blk'], 1)}; "
        f"served dom {rng_text(med4['dom'], 1)}, blk {rng_text(med4['blk'], 1)} examples, computed in exact "
        "arithmetic (deviation D14)."
        + (f" Not measured: {ladder_left_out(name)}." if a.exclude_ladder else ""))

    # =========================================================================
    # Arm B: checks against each run's hurdle table, Table 5 (CSV), Figure "generation" (column width)
    # =========================================================================
    gacc: dict[tuple, np.ndarray] = {}
    progs = defaultdict(lambda: defaultdict(int))

    def gbump(key, g, i, v):
        if key not in gacc:
            gacc[key] = np.zeros(len(tpl[g]))
        gacc[key][i] += v

    for run in runs:
        for r in run.gens:
            m, g = r["model"], r["family"]
            i = tix[g][r["template"]]
            progs[(m, g)]["n"] += 1
            progs[(m, g)][r["bucket"]] += 1
            progs[(m, g)]["empty"] += (r["raw_output"] or "").strip() == ""
            for o in json.loads(r["site_obs"] or "[]"):
                gbump((m, g, "sites"), g, i, 1)
                gbump((m, g, "reached"), g, i, bool(o["reached"]))
                gbump((m, g, "reverted"), g, i, bool(o["reached"]) and o["outcome"] == "reverted")
    gen_models = sorted({m for (m, _g) in progs}, key=model_key)
    frozen = defaultdict(lambda: defaultdict(int))
    for run in runs:
        for r in run.hurdle:
            if r["stratum"] == "ALL":
                for c in ("n_sites", "n_reached", "n_reverted", "n_valid_correct", "n_parse_fail"):
                    frozen[(r["model"], r["family"])][c] += int(r[c])
    for m in gen_models:
        for g in GRAMMARS:
            mine = {"n_sites": gacc[(m, g, "sites")].sum(), "n_reached": gacc[(m, g, "reached")].sum(),
                    "n_reverted": gacc[(m, g, "reverted")].sum(),
                    "n_valid_correct": progs[(m, g)]["VALID_CORRECT"], "n_parse_fail": progs[(m, g)]["PARSE_FAIL"]}
            if any(int(v) != frozen[(m, g)][c] for c, v in mine.items()):
                die(f"Arm B {m} {g}: {mine} != exported {dict(frozen[(m, g)])}")
    checks.append(f"Arm B site, reach, reversion, correct-program and parse-failure counts equal each run's "
                  f"hurdle table for all {len(gen_models) * len(GRAMMARS)} model x grammar groups")
    hb = {}
    for m in gen_models:
        for g in GRAMMARS:
            W = draws(tpl[g], f"{g}/figure/arm_b")
            hb[(m, g, "reach")] = ratio(gacc[(m, g, "reached")], gacc[(m, g, "sites")], W)
            hb[(m, g, "revert")] = ratio(gacc[(m, g, "reverted")], gacc[(m, g, "reached")], W)
    t5 = []
    for m in gen_models:
        for g in GRAMMARS:
            p = progs[(m, g)]
            t5.append({"phase": "4" if served(m) else "3.3", "model": name(m), "grammar": g,
                       "programs": p["n"], "empty_outputs": p["empty"], "parse_failures": p["PARSE_FAIL"],
                       "lexicon_failures": p["LEX_FAIL"],
                       "valid_wrong": p["VALID_WRONG"], "valid_vacuous": p["VALID_VACUOUS"],
                       "correct": p["VALID_CORRECT"], "sites": int(gacc[(m, g, "sites")].sum()),
                       "reached": int(gacc[(m, g, "reached")].sum()),
                       "reverted": int(gacc[(m, g, "reverted")].sum()),
                       "reach": fci(*hb[(m, g, "reach")]), "revert_given_reach": fci(*hb[(m, g, "revert")])})
    write_table(out, "T5_generation", t5, ["phase", "model", "grammar", "programs", "empty_outputs",
                                           "parse_failures", "lexicon_failures", "valid_wrong", "valid_vacuous", "correct",
                                           "sites", "reached", "reverted", "reach", "revert_given_reach"],
                "Table 5. Free generation (Arm B): greedy programs from a natural-language request",
                "Reach and reversion given reach are separate rates, never multiplied. 95% template-cluster "
                "bootstrap, B = 2000. empty_outputs: the model ended its turn at once (counted as lexicon failures).")
    FEW = 50
    fig, axes = plt.subplots(1, 2, figsize=(COL, 2.35), layout="constrained", sharey=True)
    xmax = max(100 * hb[(m, g, "reach")][0] for m in gen_models for g in GRAMMARS)
    ymax = max((100 * hb[(m, g, "revert")][0] for m in gen_models for g in GRAMMARS
                if gacc[(m, g, "reached")].sum()), default=50)
    unreached = sorted({name(m) for m in gen_models for g in GRAMMARS if gacc[(m, g, "reached")].sum() == 0})
    for k_, g in enumerate(GRAMMARS):
        ax = axes[k_]
        for m in gen_models:
            n_r = gacc[(m, g, "reached")].sum()
            if not n_r:
                continue
            col, mk = style(m)
            few = n_r < FEW
            y = 100 * hb[(m, g, "revert")][0]
            ax.plot(100 * hb[(m, g, "reach")][0], y, marker=mk, ms=4.0 if mk == "o" else 3.6, ls="none",
                    mfc="white" if few else col, mec=col if few else "white", mew=0.7 if few else 0.5,
                    zorder=2 if few else 3)
        ax.set_xlim(0, 10 * math.ceil(xmax / 10))
        ax.set_ylim(0, 10 * math.ceil(ymax / 10))
        panel(ax, "ab"[k_], GLABEL[g])
    fig.supxlabel("decision sites reached (%)", fontsize=7)
    axes[0].set_ylabel("familiar spelling at\nthe sites reached (%)")
    fig.legend(handles=group_handles() +
               [Line2D([], [], marker="o", ls="none", mfc="white", mec="0.35", mew=0.7, ms=4.0,
                       label=f"fewer than {FEW} sites reached")],
               labels=["local checkpoints", "served models", f"fewer than {FEW} sites reached (open)"],
               loc="outside upper center", ncol=2)
    save(fig, out, "fig_generation", made, book)
    tot = {ph: {k: sum(gacc[(m, g, k)].sum() for m in gen_models if served(m) == (ph == "4") for g in GRAMMARS)
                for k in ("sites", "reached", "reverted")} for ph in ("3.3", "4")}
    corr = {ph: (sum(progs[(m, g)]["VALID_CORRECT"] for m in gen_models if served(m) == (ph == "4") for g in GRAMMARS),
                 sum(progs[(m, g)]["n"] for m in gen_models if served(m) == (ph == "4") for g in GRAMMARS))
            for ph in ("3.3", "4")}

    def share(x, n):
        return f"{int(x)}/{int(n)} ({x / n:.1%})" if n else "–"

    unparsed = sorted(((sum(progs[(m, g)]["PARSE_FAIL"] + progs[(m, g)]["LEX_FAIL"] for g in GRAMMARS)
                        / sum(progs[(m, g)]["n"] for g in GRAMMARS), m) for m in gen_models if served(m)), reverse=True)
    unparsed_text = "; ".join(f"{name(m)} {v:.0%}" for v, m in unparsed if v >= 0.5)
    captions["fig_generation"] = (
        "**In free generation, models that reach a decision site mostly write the new spelling there, with large "
        "differences between models.** Greedy generation from a natural-language request, with the token table "
        f"and four worked examples in the prompt; one point per model and grammar, (a) dom, (b) blk. x: share of "
        "decision sites the program reaches (the generated text equals the target up to the site, after "
        "whitespace normalization); y: share of the reached sites where the model writes the familiar spelling. "
        f"Open markers: fewer than {FEW} sites reached, where the share is unstable. The two rates are never "
        f"multiplied. Local checkpoints: reach {share(tot['3.3']['reached'], tot['3.3']['sites'])}, familiar given "
        f"reached {share(tot['3.3']['reverted'], tot['3.3']['reached'])}; served: reach "
        f"{share(tot['4']['reached'], tot['4']['sites'])}, familiar given reached "
        f"{share(tot['4']['reverted'], tot['4']['reached'])} (Table F4)."
        + (f" Not drawn (no site reached): {', '.join(unreached)}." if unreached else "")
        + (f" Served models whose outputs were mostly not a valid program (reasoning text written first, or an "
           f"empty reply): {unparsed_text}." if unparsed_text else ""))

    # =========================================================================
    # Table A1 (CSV): the served models' precision
    # =========================================================================
    grid = defaultdict(lambda: [0, 0])
    for (m, g, sid, cond), one in single.items():
        if one and m in p4run.models:
            v = site[(m, g, sid)][cond]
            grid[m][0] += 1
            grid[m][1] += abs(v * 32 - round(v * 32)) < 1e-6
    tA = []
    for m in models:
        n_ = sum(acc[(m, g, c, "n")].sum() for g in GRAMMARS for c in CONDS)
        ties = sum(acc[(m, g, c, "tie")].sum() for g in GRAMMARS for c in CONDS)
        near = sum(acc[(m, g, c, "near")].sum() for g in GRAMMARS for c in CONDS)
        g_n, g_k = grid.get(m, (0, 0))
        tA.append({"phase": "4" if served(m) else "3.3", "model": name(m), "arm_a_margins": int(n_),
                   "ties": int(ties), "tie_share": fmt(ties / n_ if n_ else math.nan, 4),
                   "within_1_8_nat": int(near), "within_share": fmt(near / n_ if n_ else math.nan, 4),
                   "single_token_margins": g_n if served(m) else "",
                   "share_on_1_32_grid": fmt(g_k / g_n, 4) if served(m) and g_n else ""})
    write_table(out, "TA1_precision", tA, ["phase", "model", "arm_a_margins", "ties", "tie_share",
                                           "within_1_8_nat", "within_share", "single_token_margins",
                                           "share_on_1_32_grid"],
                "Table A1. Precision: ties and margins next to zero, all three Arm A conditions",
                "share_on_1_32_grid: of a served model's margins between single tokens, the share that is a whole "
                "multiple of 1/32 nat. A margin is a difference of two log-probabilities from two requests: when "
                "the server rounds its scores and both requests are computed alike, it lands on the grid; batching "
                "with other requests moves it off (Table A2). By chance alone the share would be about 0.")

    # =========================================================================
    # Table A2 (CSV): re-scoring a sample (tools/retest_api.py), for the runs that have one
    # =========================================================================
    order = ["fig_scale", "fig_table_effect", "fig_examples", "fig_generation"]
    rts, rt, tA2 = [], [], []
    for x in rds:                                   # the latest re-test of each run
        rt_dir = os.path.join(x, "analysis_addenda", "retest")
        got = sorted(f for f in os.listdir(rt_dir) if f.startswith("retest_") and f.endswith(".csv")) \
            if os.path.isdir(rt_dir) else []
        if got:
            rp = os.path.join(rt_dir, got[-1])
            p4run.inputs[f"Phase 4 {os.path.basename(x)}: analysis_addenda/retest/{got[-1]}"] = sha256_file(rp)
            rts.append(f"{os.path.basename(x)}/{got[-1]}")
            rt += [r for r in read_csv(rp) if r["note"] == "" and r["model"] not in a.exclude]
    retest = {}
    if rts:
        stored = {(r["model"], r["family"], r["site_id"]): float(site[(r["model"], r["family"], r["site_id"])]["rule"])
                  for r in rt}
        for r in rt:                       # the export prints 6 significant digits
            x, y = float(r["m_run"]), stored[(r["model"], r["family"], r["site_id"])]
            if abs(x - y) > 1e-5 * max(1.0, abs(x)):
                die(f"retest {r['model']} {r['site_id']}: m_run {r['m_run']} is not the run's margin {y}")
        checks.append(f"every one of the {len(rt)} re-scored sites' 'run' margins is the run's exported margin")
        by = defaultdict(list)
        for r in rt:
            by[r["model"]].append(r)
        for m in sorted(by, key=model_key):
            ch = sorted(abs(float(r["change"])) for r in by[m])
            med = float(np.percentile(ch, 50))
            p95 = float(np.percentile(ch, 95))
            flips = sum(r["sign_changed"] == "True" for r in by[m])
            same = sum(r["same_bits"] == "True" for r in by[m])
            retest[m] = (len(by[m]), same, flips, ch[-1])
            tA2.append({"model": name(m), "sites": len(by[m]), "same_to_the_bit": same,
                        "median_abs_change": f"{med:.4f}", "p95_abs_change": f"{p95:.4f}",
                        "max_abs_change": f"{ch[-1]:.4f}", "sign_changed": flips,
                        "sign_changed_share": f"{flips / len(by[m]):.4f}",
                        "sign_changed_within_0_1_nat": sum(1 for r in by[m] if r["sign_changed"] == "True"
                                                           and abs(float(r["m_run"])) < 0.1)})
        write_table(out, "TA2_retest", tA2, ["model", "sites", "same_to_the_bit", "median_abs_change",
                                             "p95_abs_change", "max_abs_change", "sign_changed",
                                             "sign_changed_share", "sign_changed_within_0_1_nat"],
                    "Table A2. Re-scoring a random sample of Arm A sites (rule condition) through the API",
                    f"From the re-tests {', '.join(f'`{x}`' for x in rts)} (analysis_addenda/retest/, tools/retest_api.py): the same request to the "
                    "same pinned deployment, sent again. The changes come from the server: batching with other "
                    "users' requests, or differences the API does not show.")
    no_retest = [name(m) for m in p4run.models if m not in retest]
    if no_retest:
        checks.append(f"no re-test for: {', '.join(no_retest)}")

    # =========================================================================
    # Table 7 (CSV): pairs of one lab or one set of weights (smaller vs larger; instruct vs thinking)
    # =========================================================================
    PAIRS = [  # (kind, label, first, second): the change is second minus first
        ("size", "Qwen2.5-Coder (ladder ends)", "Qwen/Qwen2.5-Coder-0.5B-Instruct", "Qwen/Qwen2.5-Coder-32B-Instruct"),
        ("size", "DeepSeek-Coder", "deepseek-ai/deepseek-coder-1.3b-instruct", "deepseek-ai/deepseek-coder-33b-instruct"),
        ("size", "OLMo 3 Instruct", "asu-rc/olmo3-7b-instruct", "asu-rc/olmo3-32b-instruct"),
        ("size", "Qwen3.5", "asu-rc/qwen35-27b", "asu-rc/qwen35-397b-a17b"),
        ("size", "Qwen3 Instruct", "asu-rc/qwen3-30b-a3b-instruct-2507", "asu-rc/qwen3-235b-a22b-instruct-2507"),
        ("size", "Qwen3 Thinking", "asu-rc/qwen3-30b-a3b-thinking-2507", "asu-rc/qwen3-235b-a22b-thinking-2507"),
        ("size", "Inkling 2", "asu-rc/inkling2-mini", "asu-rc/inkling2-small"),
        ("size", "Llama 4", "asu-rc/llama4-scout-17b", "asu-rc/llama4-maverick-17b"),
        ("size", "Hy4", "asu-rc/hy4-flash", "asu-rc/hy4"),
        ("size", "MiMo-V2.6", "asu-rc/mimo-v2-6-flash", "asu-rc/mimo-v2-6-pro"),
        ("size", "GLM (5.3-Flash vs 5.2)", "asu-rc/glm-5-3-flash", "asu-rc/glm-5-2"),
        ("thinking", "OLMo 3 32B", "asu-rc/olmo3-32b-instruct", "asu-rc/olmo3-32b-think"),
        ("thinking", "Qwen3 30B-A3B", "asu-rc/qwen3-30b-a3b-instruct-2507", "asu-rc/qwen3-30b-a3b-thinking-2507"),
        ("thinking", "Qwen3 235B-A22B", "asu-rc/qwen3-235b-a22b-instruct-2507", "asu-rc/qwen3-235b-a22b-thinking-2507"),
    ]
    pair_rows = []
    for kind, label, m1, m2 in PAIRS:
        if m1 not in models or m2 not in models:
            continue
        row = {"kind": kind, "pair": label, "first": name(m1), "second": name(m2),
               "first_B": f"{S(m1).size_b:g}", "second_B": f"{S(m2).size_b:g}"}
        for g in GRAMMARS:
            W = W_rev(g)                           # the same template resample for both: a paired interval
            b1 = (W @ acc[(m1, g, "rule", "rev")]) / (W @ acc[(m1, g, "rule", "n")])
            b2 = (W @ acc[(m2, g, "rule", "rev")]) / (W @ acc[(m2, g, "rule", "n")])
            d = rate[(m2, g, "rule")][0] - rate[(m1, g, "rule")][0]
            lo, hi = interval(b2 - b1)
            row[f"{g}_change"] = fmt(d, 4)
            row[f"{g}_ci95"] = f"[{lo:+.4f}, {hi:+.4f}]"
            row[f"{g}_excludes_zero"] = str(lo > 0 or hi < 0)
        pair_rows.append(row)
    write_table(out, "T7_pairs", pair_rows,
                ["kind", "pair", "first", "second", "first_B", "second_B", "dom_change", "dom_ci95",
                 "dom_excludes_zero", "blk_change", "blk_ci95", "blk_excludes_zero"],
                "Table 7. Pairs from one lab: the change in reversion (with the token table), second minus first",
                "kind = size: a smaller and a larger model of one family (one post-training variant); kind = "
                "thinking: the instruct and the thinking model of the same weights. Change = reversion(second) − "
                "reversion(first), as a share of sites; 95% paired template-cluster bootstrap (the same resample "
                "for both models, stream `<grammar>/reversion/instruct`), B = 2000. Exploratory.")
    n_sig = sum(r[f"{g}_excludes_zero"] == "True" for r in pair_rows for g in GRAMMARS)
    checks.append(f"pairs: {len(pair_rows)} drawn from one lab or one set of weights; {n_sig} of "
                  f"{2 * len(pair_rows)} pair x grammar changes have an interval that excludes zero")

    # =========================================================================
    # LaTeX tables for the paper (tables/*.tex: the tabular only; captions live in the paper)
    # =========================================================================
    def tx(s_):
        return str(s_).replace("&", r"\&").replace("%", r"\%").replace("_", r"\_").replace("#", r"\#")

    def tname(m):
        """A model's name in the LaTeX tables: a local checkpoint without its ' Instruct' or ' base' (its
        group, or Table E1's Kind column, says which), so the tables fit the page; a served model in full."""
        return tx(name(m) if served(m) else re.sub(r" (Instruct|base)$", "", name(m)))

    def p1(x):
        return "--" if not math.isfinite(x) else f"{100 * x:.1f}"

    def pci(pt, lohi):
        if not math.isfinite(pt):
            return "--"
        return f"{100 * pt:.1f} {{\\scriptsize[{100 * lohi[0]:.1f}, {100 * lohi[1]:.1f}]}}"

    def sgn(x, d=2):
        return f"${x:+.{d}f}$"

    def nci(pt, lohi, d=2):
        if not math.isfinite(pt):
            return "--"
        return f"{sgn(pt, d)} {{\\scriptsize[{sgn(lohi[0], d)}, {sgn(lohi[1], d)}]}}"

    def kmtxt(m, g):
        if m in a.exclude_ladder:
            return "n/m"
        r = kms.get((m, g))
        if not r:
            return "--"
        med, lo, hi = num(r["km_median"]), num(r["ci_lo"]), num(r["ci_hi"])
        if not math.isfinite(med):
            return "$>$32"
        hi_t = f"{hi:.1f}" if math.isfinite(hi) else "$>$32"
        return f"{med:.1f} {{\\scriptsize[{lo:.1f}, {hi_t}]}}"

    def never(m, g):
        r = kms.get((m, g))
        if m in a.exclude_ladder or not r or not int(r.get("n") or 0):
            return "--"
        return f"{100 * int(r['n_censored']) / int(r['n']):.0f}"

    GROUPS = (("Local checkpoints (preregistered)", lambda m: not served(m)),
              ("Served models (exploratory)", served))

    def grouped(ms):
        res = []
        for title, keep in GROUPS:
            sel = sorted((m for m in ms if keep(m)), key=lambda m: (S(m).size_b, name(m)))
            if sel:
                res.append((title, sel))
        return res

    tex_made = []

    def write_tex(name_, colspec, header, groups_rows, note, tabcolsep=None, foot=None):
        ncol = header[-1].count("&") - header[-1].count("\\&") + 1
        L = [f"% {name_}.tex: generated by phase4/code/tools/paper_figures_api.py from {runs_label}"
             " and Phase 3.3's held-out run;", "% do not edit by hand (re-run the script). " + note]
        if tabcolsep:
            L.append(f"\\setlength{{\\tabcolsep}}{{{tabcolsep}}}")
        L += [f"\\begin{{tabular}}{{{colspec}}}", "\\toprule"] + header + ["\\midrule"]
        for k_, (title, rows_) in enumerate(groups_rows):
            if title:
                L.append(f"\\multicolumn{{{ncol}}}{{@{{}}l}}{{\\textit{{{title}}}}} \\\\")
            L += ["  " + " & ".join(r_) + " \\\\" for r_ in rows_]
            if k_ < len(groups_rows) - 1:
                L.append("\\midrule")
        L += ["\\bottomrule"]
        if foot:    # one short line under the table (a symbol's meaning), in the table's own width
            L.append(f"\\multicolumn{{{ncol}}}{{@{{}}l}}{{\\scriptsize {foot}}} \\\\")
        L += ["\\end{tabular}", ""]
        text = "\n".join(L)
        if any(w in text for w in ("asu-rc", "ASU", "Voyager", "Sol ")):
            die(f"{name_}.tex would name the inference service")
        with open(os.path.join(out, "tables", f"{name_}.tex"), "w", encoding="utf-8") as fh:
            fh.write(text)
        tex_made.append(name_)

    two = ("\\cmidrule(lr){{{a}-{b}}}\\cmidrule(lr){{{c}-{d}}}")
    # F1: reversion per model
    write_tex("tabF1_reversion", "@{}lrccc ccc@{}",
              [" & & \\multicolumn{3}{c}{\\dom} & \\multicolumn{3}{c}{\\blk} \\\\",
               two.format(a=3, b=5, c=6, d=8),
               "Model & Size (B) & Table {\\scriptsize[95\\% CI]} & None & Filler & Table {\\scriptsize[95\\% CI]} & None & Filler \\\\"],
              [(t, [[tname(m), f"{S(m).size_b:g}"] + [x for g in GRAMMARS for x in
                    (pci(*rate[(m, g, "rule")]), p1(rate[(m, g, "norule")][0]), p1(rate[(m, g, "norule_lenmatched")][0]))]
                    for m in ms]) for t, ms in grouped(models)],
              "Sites reverting (%): with the token table, without it, and with a length-matched filler.",
              tabcolsep="4pt")
    # F2: rule effect per model
    write_tex("tabF2_rule_effect", "@{}lrcc cc@{}",
              [" & & \\multicolumn{2}{c}{\\dom} & \\multicolumn{2}{c}{\\blk} \\\\",
               two.format(a=3, b=4, c=5, d=6),
               "Model & Size (B) & vs.\\ none & vs.\\ filler & vs.\\ none & vs.\\ filler \\\\"],
              [(t, [[tname(m), f"{S(m).size_b:g}"] + [nci(*effect[(m, g, c)]) for g in GRAMMARS
                                                         for c in ("norule", "norule_lenmatched")]
                    for m in ms]) for t, ms in grouped(models)],
              "Mean change in the margin M (nats) when the token table is added, with 95% CIs.",
              tabcolsep="2.5pt")     # four CI columns and the longest served names: 2.5pt keeps it within 16 cm
    # F3: worked examples per model (all) and Table 3 (the open-weight models, main text)
    write_tex("tabF3_adaptation", "@{}lrcc cc@{}",
              [" & & \\multicolumn{2}{c}{\\dom} & \\multicolumn{2}{c}{\\blk} \\\\",
               two.format(a=3, b=4, c=5, d=6),
               "Model & Size (B) & Median {\\scriptsize[95\\% CI]} & Never (\\%) & Median {\\scriptsize[95\\% CI]} & Never (\\%) \\\\"],
              [(t, [[tname(m), f"{S(m).size_b:g}", kmtxt(m, "dom"), never(m, "dom"), kmtxt(m, "blk"), never(m, "blk")]
                    for m in ms]) for t, ms in grouped(models)],
              "Kaplan-Meier median worked examples until a site first switches (exact, D14); Never = censored "
              "at 32 examples; n/m = not measured.", tabcolsep="4pt")
    # Table 3 is one column wide: the medians only (the share never switched is in Table F3)
    write_tex("tab3_adaptation", "@{}lcc@{}",
              [" & \\multicolumn{2}{c}{Median examples {\\scriptsize[95\\% CI]}} \\\\",
               "\\cmidrule(lr){2-3}",
               "Model & \\dom & \\blk \\\\"],
              [(None, [[tname(m), kmtxt(m, "dom"), kmtxt(m, "blk")]
                       for m in sorted(p33.models, key=lambda m: (S(m).size_b, name(m)))])],
              "Phase 3.3's instruct models (preregistered): Kaplan-Meier median worked examples until a site "
              "first switches (exact, D14). One column wide; the share never switched is in Table F3.",
              tabcolsep="4pt")

    # F4: free generation per model
    def gshare(m, g, what):
        p = progs[(m, g)]
        if what == "valid":
            return p1((p["VALID_WRONG"] + p["VALID_VACUOUS"] + p["VALID_CORRECT"]) / p["n"]) if p["n"] else "--"
        if what == "correct":
            return p1(p["VALID_CORRECT"] / p["n"]) if p["n"] else "--"
        if what == "reach":
            return p1(hb[(m, g, "reach")][0])
        return p1(hb[(m, g, "revert")][0]) if gacc[(m, g, "reached")].sum() else "--"

    write_tex("tabF4_generation", "@{}lrcccc cccc@{}",
              [" & & \\multicolumn{4}{c}{\\dom} & \\multicolumn{4}{c}{\\blk} \\\\",
               two.format(a=3, b=6, c=7, d=10),
               "Model & Size (B) & Valid & Correct & Reach & Familiar & Valid & Correct & Reach & Familiar \\\\"],
              [(t, [[tname(m), f"{S(m).size_b:g}"] + [gshare(m, g, w) for g in GRAMMARS
                                                         for w in ("valid", "correct", "reach", "familiar")]
                    for m in ms]) for t, ms in grouped(gen_models)],
              "Free generation (%): programs valid in the language; correct; decision sites reached; familiar "
              "spelling at the sites reached.", tabcolsep="4pt")

    # G1: the served models' measurement (precision, re-test)
    def g1row(m):
        r = next(x for x in tA if x["model"] == name(m))
        s_ = S(m)
        n_, same, flips, mx = retest.get(m, (0, 0, 0, math.nan))
        return [tx(name(m)), tx(s_.quantization or "--"), f"{100 * num(r['tie_share']):.1f}",
                f"{100 * num(r['within_share']):.1f}",
                f"{same}/{n_}" if n_ else "--", f"{flips}" if n_ else "--",
                f"{mx:.2f}" if n_ else "--"]

    write_tex("tabG1_served_checks", "@{}llcc ccc@{}",
              [" & & \\multicolumn{2}{c}{Margins (\\%)} & \\multicolumn{3}{c}{Re-scored sample} \\\\",
               two.format(a=3, b=4, c=5, d=7),
               "Model & Weights & Ties & $|\\margin|<\\frac{1}{8}$ & Identical & Sign flips & Max $|\\Delta\\margin|$ \\\\"],
              [(None, [g1row(m) for m in sorted(p4run.models, key=lambda m: (S(m).size_b, name(m)))])],
              "Served models: exact ties and margins within 1/8 nat of zero (all Arm A margins); the re-scored "
              "sample (same request, same pinned deployment).", tabcolsep="4pt")

    # Table 5 (main text): pairs
    def dci(r_, g):
        lo, hi = nums_(r_[f"{g}_ci95"])
        return (f"${100 * num(r_[f'{g}_change']):+.1f}$ {{\\scriptsize[${100 * lo:+.1f}$, ${100 * hi:+.1f}$]}}"
                + ("$^{*}$" if r_[f"{g}_excludes_zero"] == "True" else ""))

    def nums_(s_):
        return [float(x) for x in s_.strip("[]").split(",")]

    def short_size(b):
        b = float(b)
        return f"{b / 1000:g}T" if b >= 1000 else f"{b:g}B"

    def comparison(r_):
        if r_["kind"] == "thinking":
            return "instruct $\\to$ thinking"
        return f"{short_size(r_['first_B'])} $\\to$ {short_size(r_['second_B'])}"

    write_tex("tab5_pairs", "@{}ll cc@{}",
              ["Family & Change & \\dom & \\blk \\\\"],
              [(title, [[tx(r_["pair"]), comparison(r_), dci(r_, "dom"), dci(r_, "blk")]
                        for r_ in pair_rows if r_["kind"] == kind])
               for kind, title in (("size", "Smaller to larger, one lab"),
                                   ("thinking", "Instruct to thinking, the same weights")) if
               any(r_["kind"] == kind for r_ in pair_rows)],
              "Change in sites reverting with the token table (percentage points), with paired 95% CIs; "
              "* = the interval excludes zero.", tabcolsep="3.5pt")

    # E1: every model, local (with the base models) and served
    cfg33 = json.load(open(os.path.join(a.phase3_3, "manifests", "run_config.json")))["config"]

    def kind_of(m):
        s_ = S(m)
        return s_.kind if not served(m) else ("thinking" if variant(m) == "think" else "instruct")

    # (the group heading says preregistered or exploratory; a dagger marks a model without a ladder result)
    e1 = [m for m in cfg33["models"]] + list(p4run.models)
    rows_e1 = []
    for title, keep in GROUPS:
        sel = sorted((m for m in e1 if keep(m)), key=lambda m: (S(m).size_b, name(m)))
        rows_e1.append((title, [[tname(m) + ("$^{\\dagger}$" if m in a.exclude_ladder else ""),
                                 tx(FAM[S(m).family][0]), kind_of(m), f"{S(m).size_b:g}",
                                 "--" if S(m).active_b is None else f"{S(m).active_b:g}",
                                 "bf16, fp32 head" if not served(m) else tx(S(m).quantization or "--")]
                                for m in sel]))
    left_out = [name(x) for x in a.exclude]
    write_tex("tabE1_all_models", "@{}lllrrl@{}",
              ["Model & Family & Kind & Total (B) & Active (B) & Weights \\\\"], rows_e1,
              "Every model scored. Left out of every result: " + (", ".join(left_out) or "none")
              + " (see the run records). Set it at \\footnotesize on a page of its own (table*[p]).",
              tabcolsep="4pt",
              foot=("$^{\\dagger}$ No worked-example (ladder) result: see Appendix G." if a.exclude_ladder else None))

    # Table 1 (main text): the model groups
    def span(ms):
        z = sorted(S(m).size_b for m in ms)
        f = (lambda b: f"{b / 1000:g}T" if b >= 1000 else f"{b:g}")
        return f"{f(z[0])}--{f(z[-1])}"

    def famlist(ms):
        seen = []
        for m in sorted(ms, key=lambda m: S(m).size_b):
            f = FAM[S(m).family][0]
            if f not in seen:
                seen.append(f)
        return ", ".join(seen)

    p33_all = list(cfg33["models"])
    run_groups = []
    for x in rds:
        cfg_ = json.load(open(os.path.join(x, "manifests", "run_config.json")))["config"]
        ms = [m for m in cfg_["models"] if m in p4run.models]
        if ms:
            run_groups.append(ms)
    labels = {0: "Served: mid-size", 1: "Served: largest per lab", 2: "Served: pairs"}
    t1_rows = [["Local checkpoints", tx(famlist(p33_all)), f"{len(p33_all)}", span(p33_all)]]
    for i_, ms in enumerate(run_groups):
        t1_rows.append([labels.get(i_, f"Served: run {i_ + 1}"), tx(famlist(ms)), f"{len(ms)}", span(ms)])
    write_tex("tab1_models", "@{}p{1.75cm}p{2.9cm}rl@{}",
              ["Group & Families & Models & Size (B) \\\\"], [(None, t1_rows)],
              f"The model groups (every model: Table E1). One column wide. The local models are "
              f"{sum(1 for m in p33_all if S(m).kind == 'instruct')} instruct and "
              f"{sum(1 for m in p33_all if S(m).kind == 'base')} base checkpoints.", tabcolsep="3pt")

    # Table 2 (main text): H4, from Phase 3.3's own tables (its registered held-out results)
    h4p = os.path.join(a.phase3_3, "analysis_addenda", "paper_figures", "tables", "T2_h4.csv")
    cfp = os.path.join(a.phase3_3, "analysis_addenda", "exploratory", "cross_family_h4_summary.csv")
    if os.path.exists(h4p) and os.path.exists(cfp):
        p33.inputs["Phase 3.3: paper_figures/tables/T2_h4.csv"] = sha256_file(h4p)
        p33.inputs["Phase 3.3: exploratory/cross_family_h4_summary.csv"] = sha256_file(cfp)
        cons = {(r["grammar"], r["instruct model"].lower()): r["own − consensus [95% CI]"] for r in read_csv(cfp)}

        def ci3(s_, d=2, sign=True):
            v = [float(x.replace("−", "-")) for x in re.findall(r"[-+−]?\d+\.\d+", s_)]
            f = (lambda z: f"${z:+.{d}f}$") if sign else (lambda z: f"{z:.{d}f}")
            return f"{f(v[0])} {{\\scriptsize[{f(v[1])}, {f(v[2])}]}}"

        by_base = {m.split("/")[-1].lower(): m for m in R.REGISTRY}
        h4_in = []
        for r in read_csv(h4p):
            base = r["pair"].lower()
            inst = base[:-5] + "-instruct" if base.endswith("-base") else base + "-instruct"
            c = cons.get((r["grammar"], inst))
            if c is None or inst not in by_base:
                die(f"H4 table: no instruct model or inheritance row for {r['pair']} {r['grammar']}")
            h4_in.append((by_base[inst], r, c))
        h4_in.sort(key=lambda z: (S(z[0]).size_b, name(z[0]), GRAMMARS.index(z[1]["grammar"])))
        h4_rows, prev = [], None
        for m_i, r, c in h4_in:
            pair_txt = tx(name(m_i).replace(" Instruct", ""))
            h4_rows.append([pair_txt if m_i != prev else "", f"\\{r['grammar']}",
                            ci3(r["AUROC [95% CI]"], sign=False), ci3(r["Δ vs identity (C1)"]),
                            ci3(r["Δ vs length (C2)"]), ci3(c)])
            prev = m_i
        write_tex("tab2_h4", "@{}ll cccc@{}",
                  ["Pair & & AUROC & $\\Delta$ identity (C1) & $\\Delta$ length (C2) & Own $-$ consensus \\\\"],
                  [(None, h4_rows)],
                  "H4 (confirmatory, Phase 3.3): AUROC of the base model's margin for where the instruct twin "
                  "reverts, its gains over the registered baselines, and own base minus the other-lineage "
                  "consensus (exploratory).", tabcolsep="3pt")
    checks.append(f"LaTeX tables written: {', '.join(tex_made)} (none names the inference service)")

    # =========================================================================
    # captions, provenance
    # =========================================================================
    book.close()
    with open(os.path.join(out, "CAPTIONS.md"), "w", encoding="utf-8") as fh:
        fh.write(f"# Figure captions ({runs_label}, with Phase 3.3's held-out run)\n\n"
                 "Each figure is in PDF, SVG and 300-dpi PNG; `ALL_FIGURES.pdf` has them all. The numbers are in "
                 "`tables/`.\n\n**Status:** Phase 4's numbers are development results (exploratory): "
                 "`phase4/PREREGISTRATION.md` was a draft when the run was made. Phase 3.3's are its registered "
                 "held-out results, on the same cells.\n\n")
        for k in order:
            fh.write(f"## {k}\n\n{captions[k]}\n\n")
    where = {"fig_scale": "Section 5, *Scale does not cure it* (`figure*`, text width)",
             "fig_table_effect": "Section 5, *Models revert even with the token table* (column width)",
             "fig_examples": "Section 5, *Worked examples switch sites* (column width)",
             "fig_generation": "Section 5, *In free generation* (column width)"}
    tex_where = {"tab1_models": "Section 4, Table 1 (column width)", "tab2_h4": "Section 5, Table 2 (`table*`)",
                 "tab3_adaptation": "Section 5, Table 3 (column width)",
                 "tab5_pairs": "Section 5, served models, Table 5 (`table*`)",
                 "tabE1_all_models": "Appendix E", "tabF1_reversion": "Appendix F", "tabF2_rule_effect": "Appendix F",
                 "tabF3_adaptation": "Appendix F", "tabF4_generation": "Appendix F",
                 "tabG1_served_checks": "Appendix G"}
    with open(os.path.join(out, "README.md"), "w", encoding="utf-8") as fh:
        fh.write(f"# The paper's results ({runs_label}, with Phase 3.3's held-out run)\n\n"
                 "Everything the paper shows from the experiments, made by "
                 "`phase4/code/tools/paper_figures_api.py` and copied into `papers/acl2027/` by "
                 "`phase4/scripts/finalize_paper_results.sh`. Do not edit these files: re-run the script.\n\n"
                 f"**Models:** {len(p33.models)} instruct local checkpoints (Phase 3.3, preregistered) and {len(p4run.models)} served models (Phase 4, exploratory)"
                 + (f"; left out of every result: {', '.join(name(x) for x in a.exclude)}" if a.exclude else "")
                 + (f"; left out of the worked-example results only: {', '.join(name(x) for x in a.exclude_ladder)}"
                    if a.exclude_ladder else "") + ".\n\n"
                 "## Figures (PDF for the paper; PNG and SVG to look at; captions in `CAPTIONS.md`)\n\n"
                 "Drawn at the size the paper prints them, so their 7-pt type stays 7 pt. No numbers inside: "
                 "they are in the tables.\n\n| file | where in the paper |\n|---|---|\n")
        for k in order:
            fh.write(f"| `{k}.pdf` | {where.get(k, '')} |\n")
        fh.write("\n## LaTeX tables (`tables/*.tex`: the tabular only; the caption stays in the paper)\n\n"
                 "| file | where in the paper |\n|---|---|\n")
        for k in tex_made:
            fh.write(f"| `tables/{k}.tex` | {tex_where.get(k, '')} |\n")
        fh.write("\n## Numbers\n\n- `tables/*.csv` and `*.md`: every number, with its interval (T1-T7, TA1, TA2).\n"
                 "- `papers/acl2027/preamble/numbers.tex`: the numbers the text states, as LaTeX commands "
                 "(`phase4/scripts/paper_numbers.py` reads T1-T4 from here).\n"
                 "- `PROVENANCE.md`: the inputs (sha256), and every check the script made before drawing.\n")
    with open(os.path.join(out, "PROVENANCE.md"), "w", encoding="utf-8") as fh:
        fh.write(f"# Provenance ({runs_label})\n\n")
        fh.write(f"- made: {datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')}\n")
        fh.write(f"- script: `phase4/code/tools/paper_figures_api.py` (sha256 {sha256_file(__file__)[:16]}…)\n")
        for k_, c_ in cfg4s.items():
            fh.write(f"- Phase 4 run: `{k_}`; config hash {CFG.RunConfig.from_dict(c_).config_hash()[:12]}\n")
        if p4run.d14 or p33.d14:
            fh.write(f"- Kaplan-Meier medians and intervals corrected by deviation D14 (analysis_addenda/km_median_d14/) "
                     f"for: {', '.join(p33.d14 + p4run.d14)}\n")
        fh.write(f"- Phase 3.3 run: `{a.phase3_3}` (instruct models only)\n")
        fh.write(f"- bootstrap: B = {B}, seed {SEED}, template clusters, Phase 3.3's streams "
                 "(`<grammar>/reversion/instruct`, `<grammar>/figure/arm_b`)\n\n")
        fh.write("## Checks (each one refuses on a mismatch)\n\n")
        for c in checks:
            fh.write(f"- {c}\n")
        fh.write("\n## Inputs (sha256)\n\n")
        for k, v in sorted({**p33.inputs, **p4run.inputs}.items()):
            fh.write(f"- {k}: `{v}`\n")
    print(f"{len(made)} figures, {len(os.listdir(os.path.join(out, 'tables'))) // 2} tables -> {out}")
    for c in checks:
        print("  check:", c)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
