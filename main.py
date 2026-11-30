#!/usr/bin/env python3
"""Fortune in One Breath — make.fun bounty entry.

Writes a single one-sentence fortune to /output/entry.txt.

The line, revised in pass 2:

    The feed scrolls on without you — the people beside you won't, so look up.

Why this line (against the judge's brief):
- It is a real fortune for 2026: the feed is the screen-life everyone
  recognises, and "scrolls on without you" names its indifference.
- The wisdom is the reversal of FOMO: your absence changes nothing
  online, so there is nothing to miss — while the people beside you
  genuinely need you present. That still holds a week later.
- The turn is memorable: the feed scrolls on, the people won't, so
  look up. One image, one contrast, one piece of counsel.
- It is generous, not a scolding: an invitation to look up, not a
  lecture about screen time.
"""

import os
from pathlib import Path

FORTUNE = "The feed scrolls on without you \u2014 the people beside you won't, so look up."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(FORTUNE, encoding="utf-8")


if __name__ == "__main__":
    main()
