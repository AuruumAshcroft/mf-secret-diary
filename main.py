#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes the single brutally honest diary line to
$MAKEFUN_OUTPUT_DIR/entry.txt (make.fun gate: UTF-8 text, 1-280 chars).
Stdlib only.
"""

import os
from pathlib import Path

ENTRY = (
    "He asks me the same question three different ways until I hand him "
    "the version of the truth that lets him keep the mistake he already made."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    print(entry_path)


if __name__ == "__main__":
    main()
