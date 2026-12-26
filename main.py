#!/usr/bin/env python3
"""Bed by Ten, Lamp Off — one-sentence entry.

Writes the exact entry text to ``entry.txt`` inside ``OUTPUT_DIR``
(default ``/output``), with no trailing newline. Deterministic:
no randomness, no network, no timestamps.
"""

import os
import sys
from pathlib import Path

ENTRY = "Tonight I'm actually getting into bed by ten with the lamp off, because there is no way I'm feeling like this again at 7:15 tomorrow."
MAX_CHARS = 240


def main() -> int:
    if "\n" in ENTRY or "\r" in ENTRY:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if len(ENTRY) > MAX_CHARS:
        print(f"error: entry is {len(ENTRY)} chars, max is {MAX_CHARS}", file=sys.stderr)
        return 1
    if not ENTRY or ENTRY != ENTRY.strip():
        print("error: entry must be non-empty with no surrounding whitespace", file=sys.stderr)
        return 1
    if ENTRY[-1] not in ".!?":
        print("error: entry must end with terminal punctuation", file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8", newline="")
    print(f"wrote {output_dir / 'entry.txt'} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
