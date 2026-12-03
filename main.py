#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes a single short line -- a funny excuse for being late to work --
to entry.txt inside the output directory the harness provides.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late \u2014 my smart lock updated itself overnight "
    "and now it only lets my landlord in."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
