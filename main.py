#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Three-word production outage alert — make.fun entry.

Writes one line to /output/entry.txt: exactly three words before a brief
parenthetical reason. Stdlib only, no network, no arguments.
"""
from pathlib import Path

ENTRY = "Error Page Thriving (only thing in prod that scales)"

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    # Competition gate: UTF-8 text, 1-140 characters, not only whitespace.
    # Brief: exactly three words before the parenthetical reason.
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(ENTRY)}")
    if len(ENTRY.split("(", 1)[0].split()) != 3:
        raise ValueError("entry must have exactly three words before '('")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
