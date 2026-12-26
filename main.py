#!/usr/bin/env python3
"""Typing Dots, Then Nothing: The One-Liner Contest.

Writes one line (<=140 characters) to entry.txt in MAKEFUN_OUTPUT_DIR,
or /output when that variable is not set.
"""

import os
from pathlib import Path

ENTRY = (
    "You typed for three minutes, sent nothing, my coffee went cold "
    "twice today; even autocorrect eventually commits to something."
)


def main() -> None:
    assert len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
