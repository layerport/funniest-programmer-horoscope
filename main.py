"""Funniest one-line programmer horoscope — make.fun bounty entry.

Writes a single original horoscope line to entry.txt.
Deterministic, stdlib only, no network, no clock, no randomness.
"""

import os
from pathlib import Path

ENTRY = (
    "The stars say your Friday deploy will go perfectly, "
    "which is how you will know the 3 a.m. pager is definitely for you."
)


def main() -> None:
    # Gate check, done up front so a broken line never ships silently:
    # one line, 1-159 characters, no trailing newline in the file.
    assert 1 <= len(ENTRY) <= 159, "entry must be 1-159 characters"
    assert "\n" not in ENTRY and ENTRY.strip() != "", "entry must be one line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
