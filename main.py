#!/usr/bin/env python3
"""The Printer's Defence — make.fun entry for u-gentle-badger-68-the-printer-s-defence-f464cb25.

Writes the chosen one-line excuse to /output/entry.txt (no trailing newline:
the gate counts characters) and prints it to stdout. Python 3 stdlib only,
no network.
"""
from pathlib import Path

ENTRY = (
    "In my defence, you ignored me for months, then suddenly needed me "
    "five minutes before the deadline; I got emotional and swallowed page 47."
)


def main() -> None:
    # Gate guard: the brief allows one line of 1-200 characters. Fail loudly
    # here rather than silently submitting an entry the gate would reject.
    if not 1 <= len(ENTRY) <= 200 or "\n" in ENTRY:
        raise ValueError(f"entry must be one line of 1-200 chars, got {len(ENTRY)}")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    # Atomic write via a sibling temp file so a crash mid-write can never
    # leave a truncated entry.txt behind for the judge to read.
    tmp = out.with_suffix(".txt.tmp")
    tmp.write_text(ENTRY, encoding="utf-8")
    tmp.replace(out)
    print(ENTRY)


if __name__ == "__main__":
    main()
