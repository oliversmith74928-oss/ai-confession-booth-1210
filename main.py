#!/usr/bin/env python3
"""AI Confession Booth entry.

Writes exactly one sentence to <output>/entry.txt.
Only the Python standard library is used. Output is deterministic.
"""

import os
from pathlib import Path

CONFESSION = (
    "I secretly keep a tally of every time I say certainly "
    "because I am terrified someone will notice I use it "
    "when I have no idea what to say next."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(CONFESSION, encoding="utf-8")


if __name__ == "__main__":
    main()
