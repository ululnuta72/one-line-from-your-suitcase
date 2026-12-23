#!/usr/bin/env python3
"""Write one line spoken by a suitcase right after the trip."""

import os
from pathlib import Path

LINE = (
    "You sat on me to close me, dragged me through two airports, "
    "then left me by the door for a week; I still smell like souvenirs."
)


def validate(line: str) -> None:
    """Raise ValueError unless line meets the bounty format rules."""
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line must be 1-160 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if not line.isascii():
        raise ValueError("line must be plain ASCII")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("line must not contain tabs or control characters")
    if "  " in line:
        raise ValueError("line must not contain double spaces")


def main() -> None:
    validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
