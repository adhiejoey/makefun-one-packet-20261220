#!/usr/bin/env python3
"""Amber Butter, Glossy Strands.

One sentence, one upgrade: brown the seasoning in butter.
Python 3 standard library only; deterministic, no network.
"""

import os
from pathlib import Path

# The single upgrade, told the way a cook would plate it:
# the technique first, then what it does to every strand.
TECHNIQUE = "Brown seasoning in foaming butter till nutty-amber;"
PAYOFF = "toss noodles through it: glossy, toasty, caramel-sweet."

MAX_CHARS = 180


def build_sentence() -> str:
    """Join technique and payoff into a single sentence."""
    return f"{TECHNIQUE} {PAYOFF}"


def main() -> None:
    sentence = build_sentence()
    assert "\n" not in sentence, "one packet, one sentence"
    assert sentence.count(".") == 1, "exactly one full stop"
    assert 1 <= len(sentence) <= MAX_CHARS, f"sentence is {len(sentence)} chars"
    # Deliciousness is judged first, so the sensory payoff stays at
    # the end where a chef reads it last and remembers it longest.
    assert sentence.endswith("caramel-sweet."), "sweetness gets the last word"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(sentence, encoding="utf-8")
    print(sentence)


if __name__ == "__main__":
    main()
