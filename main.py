#!/usr/bin/env python3
"""Write the cat's out-of-office auto-reply to entry.txt.

Stdlib only. Writes $OUTPUT_DIR/entry.txt when OUTPUT_DIR is set,
otherwise /output/entry.txt. Creates the output directory if missing
and never removes it.
"""

import os
from pathlib import Path

LINE = (
    "Auto-reply: My human returns Sunday. I reviewed your email from his "
    "warm laptop, found no tuna attached, marked it read with one paw, "
    "and scheduled it for deletion by sitting on Delete."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
