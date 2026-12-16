#!/usr/bin/env python3
"""Writes the cat's 3 A.M. text as one line to entry.txt in the output dir."""
import os
from pathlib import Path

TEXT = (
    "update: the hallway ghost and i have reached an agreement now. "
    "he gets the hallway, i get your pillow, you get neither."
)


# The ghost keeps the hallway; the pillow changes ownership tonight.
def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
