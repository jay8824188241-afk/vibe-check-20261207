#!/usr/bin/env python3
"""Vibe Check entry: one line naming the vibe a lived-in codebase gives off.

The line is kept as a single constant so the gate checks below read
exactly like the rules they guard: 1-199 characters, UTF-8 text,
not only whitespace, and a single line (one sentence, no padding).
"""

import os
import sys

# Revised: full sentence naming the codebase up front, auth copies that
# drift apart ("disagree on Tuesdays"), and an ownership vacuum on the
# one utils file everyone depends on -- specific, true, and fresh.
VIBE_LINE = (
    "Our codebase is a kitchen drawer with five date formatters, "
    "three auth copies that disagree on Tuesdays, and a "
    "utils_FINAL_v2_really.py everyone imports but nobody owns."
)

GATE_MIN = 1
GATE_MAX = 199


def check_gate(text: str) -> None:
    """Raise ValueError if the line would fail the sealed gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text.strip() == "":
        raise ValueError("entry must not be only whitespace")
    n = len(text)
    if n < GATE_MIN or n > GATE_MAX:
        raise ValueError(f"entry is {n} characters; gate allows {GATE_MIN}-{GATE_MAX}")
    # UTF-8 round-trip: the gate reads the file as UTF-8 text.
    text.encode("utf-8").decode("utf-8")


def resolve_destination(argv: list[str]) -> str:
    """Default to /output/entry.txt; an optional first arg overrides it."""
    if len(argv) > 1 and argv[1].strip():
        return argv[1]
    return "/output/entry.txt"


def main(argv: list[str]) -> int:
    check_gate(VIBE_LINE)
    dest = resolve_destination(argv)
    parent = os.path.dirname(os.path.abspath(dest))
    os.makedirs(parent, exist_ok=True)
    with open(dest, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(VIBE_LINE)
    print(f"wrote {len(VIBE_LINE)} characters to {dest} (gate {GATE_MIN}-{GATE_MAX})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
