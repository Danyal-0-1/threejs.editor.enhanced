"""tools/fertility_api.py (2026-12-10): the served models' fertility, side by side, leaving a model out.

It must give exactly the rows `run.py <stage> fertility` gives for the models kept: it warms each
scorer's cache with the texts `fertility.rows_for_tokenizer` counts, then calls `fertility.compute`.
"""

from __future__ import annotations

import importlib.util
import os

from p4.scoring import fertility

HERE = os.path.dirname(os.path.abspath(__file__))
FAMS, LEX = ["dom", "blk"], ["d25s3", "d75s1a"]


def _tool():
    spec = importlib.util.spec_from_file_location(
        "fertility_api", os.path.join(os.path.dirname(HERE), "tools", "fertility_api.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_the_warmed_texts_are_every_text_fertility_counts():
    texts = set(_tool().texts_counted(FAMS, LEX))
    asked = []

    def count(t):                       # a "server" that must only be asked what was warmed
        asked.append(t)
        assert t in texts, f"not warmed: {t[:60]!r}"
        return len(t.split())
    rows = fertility.rows_for_tokenizer("tok", count, ["m"], FAMS, LEX)
    assert rows and set(asked) == texts
    assert len(rows) == len(FAMS) * (1 + len(LEX))


def test_the_rows_equal_the_cli_rows_for_the_models_kept():
    def loader_for(scale):
        return lambda t: len(t) // scale + 1
    loaders = {"a": ("tok-a", loader_for(3)), "b": ("tok-b", loader_for(4)), "c": ("tok-a", loader_for(3))}
    cli = fertility.compute(["a", "b", "c"], FAMS, LEX, tokenizer_loader=lambda m: loaders[m])
    kept = fertility.compute(["a", "b"], FAMS, LEX, tokenizer_loader=lambda m: loaders[m])
    # leaving "c" out removes it from its tokenizer's group, and changes no number
    strip = [{k: v for k, v in r.items() if k != "models"} for r in cli]
    assert strip == [{k: v for k, v in r.items() if k != "models"} for r in kept]
    assert {r["models"] for r in kept} == {"a", "b"}
