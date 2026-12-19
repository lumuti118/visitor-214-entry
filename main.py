#!/usr/bin/env python3
"""Write the Visitor 214 competition entry as one UTF-8 line."""

import os
from pathlib import Path

ENTRY = (
    "Visitor 214 excuses lateness: at 7:12, a pigeon stole my badge; "
    "my fern got a badge and parking permit; I'm Visitor 214. "
    "Download before the fern gets promoted."
)


def main() -> None:
    """Create the selected output directory and write entry.txt."""
    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
