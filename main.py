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
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
