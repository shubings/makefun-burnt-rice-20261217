#!/usr/bin/env python3
"""Save the Burnt Rice entry."""
import os
from pathlib import Path

ENTRY = """1. Don't stir or scrape. Spoon only the pale top layer into a clean bowl, stopping well above the dark crust.
2. Lay a slice of white bread on the rice, cover 5 minutes — it absorbs the smoky smell.
3. Remove the bread, fluff with a fork, serve. Fluffy, separate, secret kept."""

CAP = 280


def main() -> None:
    assert 1 <= len(ENTRY) <= CAP, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        Path(out_dir).mkdir(parents=True, exist_ok=True)
        target = Path(out_dir) / "entry.txt"
        target.write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
