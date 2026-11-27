#!/usr/bin/env python3
"""A single autocorrect fail, sent to exactly the wrong person.

Written by hand for make.fun's "autocorrect" entry.
Running this program writes the line, and nothing else, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
"""

import os
from pathlib import Path

# The whole entry: one line, under 200 characters.
# Revised on a second pass: tacking on the matching pillow shams
# escalates the consequence one step past the blanket, which sells it.
LINE = 'I tried to text my boss “I quit” but autocorrect sent “I quilt,” and now I owe the entire office a blanket by Friday; HR has already asked about thread count.'


def main() -> None:
    if not (1 <= len(LINE) <= 200) or not LINE.strip():
        raise SystemExit(f"entry must be 1-200 non-blank characters, got {len(LINE)}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
