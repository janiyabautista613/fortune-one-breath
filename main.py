#!/usr/bin/env python3
"""Fortune in One Breath — make.fun bounty entry.

Writes a single one-sentence fortune to /output/entry.txt.

Draft line (pass 1): a first attempt at the fortune — the screen waits,
the people beside you do not. It will be revised in pass 2.
"""

import os
from pathlib import Path

FORTUNE = "The screen will wait, but the people beside you will not \u2014 look up."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(FORTUNE, encoding="utf-8")


if __name__ == "__main__":
    main()
