"""fertility_api.py — `run.py <stage> fertility` for a run's SERVED models, side by side, leaving
out a model whose deployment does not answer.

    python3 tools/fertility_api.py --run dev-20261210a [--exclude MODEL ...] [--workers 4] [--root DIR]

WHY (2026-12-10). `run.py dev fertility` counts every text's tokens with one request at a time,
model after model, and it needs every model of the run. For the frontier run that is about 1,500
requests per model, one after another, and GLM-5.3's deployment did not answer in time (it was
stopped and left out of every result). This tool gives the same rows for the models kept:

- the same texts and the same arithmetic: it calls `p4.scoring.fertility.compute` itself, with the
  same tokenizer loader as `run.py` (`fertility.load_tokenizer`: the pinned deployment's own
  tokenizer, through the API);
- faster: every distinct text is first counted through each model's scorer with `--workers`
  requests at a time, and the models side by side; `compute` then reads the scorer's cache.

OUTPUT: <run>/manifests/fertility.json (the format `run.py` writes, which the export reads) and
<run>/manifests/fertility_provenance.json (who made it, which models were left out, and why).
It refuses to overwrite an existing fertility.json.
"""

from __future__ import annotations

import argparse
import concurrent.futures as cf
import datetime
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))

from p4.governance import registry as R  # noqa: E402
from p4.runtime import config as CFG  # noqa: E402
from p4.scoring import fertility  # noqa: E402


def texts_counted(families, lexicons) -> list[str]:
    """Every text `fertility.rows_for_tokenizer` counts, found by running it with a recorder."""
    seen: dict[str, None] = {}

    def rec(t: str) -> int:
        seen.setdefault(t, None)
        return 1
    fertility.rows_for_tokenizer("recorder", rec, [], families, lexicons)
    return list(seen)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--run", required=True)
    ap.add_argument("--exclude", nargs="*", default=[], help="served models to leave out")
    ap.add_argument("--reason", default="", help="why they are left out (written to the provenance)")
    ap.add_argument("--workers", type=int, default=4, help="requests at a time, per model")
    ap.add_argument("--root", default=None)
    a = ap.parse_args(argv)
    root = a.root or CFG.results_root()
    rd = os.path.join(root, a.run)
    out_p = os.path.join(rd, "manifests", "fertility.json")
    if os.path.exists(out_p):
        raise SystemExit(f"REFUSED: {out_p} exists; this tool never overwrites it")
    cfg = CFG.RunConfig.from_dict(json.load(open(os.path.join(rd, "manifests", "run_config.json")))["config"])
    unknown = [m for m in a.exclude if m not in cfg.models]
    if unknown:
        raise SystemExit(f"REFUSED: not models of {a.run}: {unknown}")
    if any(not R.is_api(m) for m in cfg.models):
        raise SystemExit("REFUSED: this tool is for runs of served models only; use run.py fertility")
    pins = json.load(open(os.path.join(root, "model_pins.json")))["pins"]
    models = [m for m in cfg.models if m not in a.exclude]
    texts = texts_counted(cfg.families, cfg.lexicons)
    started = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")

    def warm(m):
        tid, count = fertility.load_tokenizer(m, pins)       # the loader run.py uses
        with cf.ThreadPoolExecutor(max_workers=max(1, a.workers)) as ex:
            list(ex.map(count, texts))                         # fills the scorer's cache of ids
        print(f"{m}: {len(texts)} texts counted ({tid})", flush=True)
        return m, (tid, count)

    with cf.ThreadPoolExecutor(max_workers=len(models)) as ex:
        loaders = dict(ex.map(warm, models))
    rows = fertility.compute(models, cfg.families, cfg.lexicons, tokenizer_loader=lambda m: loaders[m])
    json.dump(rows, open(out_p, "w"), indent=1)
    prov = {"tool": "phase4/code/tools/fertility_api.py", "run": a.run, "started_utc": started,
            "finished_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
            "models": models, "excluded": a.exclude, "reason": a.reason,
            "texts_per_model": len(texts), "rows": len(rows),
            "same_as": "run.py <stage> fertility for the models kept (fertility.compute, load_tokenizer)"}
    json.dump(prov, open(os.path.join(rd, "manifests", "fertility_provenance.json"), "w"), indent=1)
    print(f"fertility: {len(rows)} rows across {len({r['tokenizer_id'] for r in rows})} tokenizer(s) -> {out_p}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
