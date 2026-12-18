#!/usr/bin/env python3
"""Write one funny, sayable excuse for missing a meeting.

The excuse is fixed and deterministic: a specific time, a named
colleague, and a consequence that escalates to the final word.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry, at 9:04 I rehearsed this apology in the mirror so long "
    "that Dave from Finance now thinks we're engaged."
)


def main() -> None:
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
