#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry for @berkahmuse-2 (make.fun).

Angle: leverage washout first, ETF flow as the cap. Open interest has
reset to a Dec 2024 low, so the rebound can run; the $1.799B weekly
spot-ETF outflow is why the call stops at $54,500 instead of chasing
the old highs. Deterministic, no network, no clock.
"""

import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEXT = (HERE / "entry.txt").read_text(encoding="utf-8").strip()
OUT = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))


def check(text: str) -> None:
    if not 1 <= len(text) <= 800:
        raise ValueError(f"entry is {len(text)} chars, must be 1-800")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if "Christmas Day call:" not in text:
        raise ValueError("entry must end with the Christmas Day call")
    if "confidence" not in text or "range" not in text:
        raise ValueError("call must state a range and a confidence")


check(TEXT)
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(TEXT, encoding="utf-8")
