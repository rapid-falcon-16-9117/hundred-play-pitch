#!/usr/bin/env python3
"""Tideglass — a four-line game pitch for The Hundred-Play Pitch Jam.

Writes the pitch to $MAKEFUN_OUTPUT_DIR/entry.txt, falling back to
/output/entry.txt when the variable is not set.
"""

import os
import sys

PITCH = """Tideglass
You are the last lighthouse keeper on a sea that rewinds itself every dawn, so every lamp you lit yesterday is dark again.
In the first thirty seconds you wade knee-deep through the shallows, relight three lamps with a flint striker, and sprint back up the rocks as the first wave rolls in to drown them.
Each run deals a different one of seven tide charts and three lamp oils, so the exposed rocks, the safe path, and which lamps burn longest all change, and every tenth run the sea returns one lamp you lost, so you keep coming back to complete the set of twelve."""

OUTPUT_NAME = "entry.txt"


def entry_path() -> str:
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, OUTPUT_NAME)


def check_pitch(text: str) -> None:
    """Validate the gate: 1-800 chars, exactly 4 non-empty lines."""
    if not 1 <= len(text) <= 800:
        raise ValueError(f"pitch is {len(text)} chars, must be 1-800")
    lines = [line for line in text.splitlines() if line.strip()]
    if len(lines) != 4:
        raise ValueError(f"pitch has {len(lines)} non-empty lines, must be 4")


def main() -> int:
    check_pitch(PITCH)
    path = entry_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(PITCH)
    print(f"Wrote {len(PITCH)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
