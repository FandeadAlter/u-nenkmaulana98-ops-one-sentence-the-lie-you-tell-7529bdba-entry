#!/usr/bin/env python3
"""I'll Just Check One Notification — one-sentence entry.

Writes the exact entry text to ``entry.txt`` inside ``OUTPUT_DIR``
(default ``/output``), with no trailing newline. Deterministic:
no randomness, no network, no timestamps.
"""

import os
import sys
from pathlib import Path

ENTRY = "I'll just check one notification before I get up, I tell myself at 6:58, and then it's 7:41 and I'm brushing my teeth in the shower while reading an email I already know I won't answer."
MAX_CHARS = 240


def validate(text: str) -> str | None:
    """Return an error message if text breaks the entry rules, else None."""
    if not text or text != text.strip():
        return "entry must be non-empty with no surrounding whitespace"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if len(text) > MAX_CHARS:
        return f"entry is {len(text)} chars, max is {MAX_CHARS}"
    if text[-1] not in ".!?":
        return "entry must end with terminal punctuation"
    return None


def main() -> int:
    problem = validate(ENTRY)
    if problem is not None:
        print(f"error: {problem}", file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    if output_dir.exists() and not output_dir.is_dir():
        print(
            f"error: OUTPUT_DIR {output_dir} exists and is not a directory",
            file=sys.stderr,
        )
        return 1
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    # Atomic write: stage in the same directory, then rename over the
    # target so readers never see a partial file.
    tmp = output_dir / ".entry.txt.tmp"
    try:
        tmp.write_text(ENTRY, encoding="utf-8", newline="")
        tmp.replace(target)
    except OSError as exc:
        tmp.unlink(missing_ok=True)
        print(f"error: could not write {target}: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {target} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
