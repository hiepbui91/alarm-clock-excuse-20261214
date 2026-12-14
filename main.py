#!/usr/bin/env python3
"""Write one funny line: the alarm clock's excuse for not waking you."""

import os
from pathlib import Path

LINE = (
    "I woke you at 7:00, 7:09, and 7:18 — after the third snooze and a "
    "flight into the wall, I clocked out; even an alarm can quit a toxic workplace."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
