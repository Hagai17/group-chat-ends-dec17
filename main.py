#!/usr/bin/env python3
"""The One Reply That Ends Any Group-Chat Argument.

    cool, whoever's right can explain it to my mom. she's in this chat now

Group chats don't end when someone wins; they end when continuing gets
expensive. This reply sets the winner's prize at "explain your whole rant
to a parent who may already be reading" -- a prize nobody claims, in any
chat, at any age. No setup, no follow-up: the typing bubbles just die.
The full stop before "she's" is the door closing; everything after it is
already too late to take back.
"""

import os
import sys

LINE = "cool, whoever's right can explain it to my mom. she's in this chat now"

MAX_WORDS = 25
MIN_CHARS = 1
MAX_CHARS = 280


def validate(line: str) -> None:
    """Raise ValueError if the line breaks any bounty gate."""
    words = len(line.split())
    if words > MAX_WORDS:
        raise ValueError(f"{words} words exceeds the {MAX_WORDS}-word limit")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"{len(line)} chars outside the {MIN_CHARS}-{MAX_CHARS} char gate"
        )
    if "\n" in line:
        raise ValueError("must be a single message, no newlines")


def main() -> int:
    try:
        validate(LINE)
    except ValueError as error:
        print(f"self-check failed: {error}", file=sys.stderr)
        return 1

    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")

    print(LINE)
    print(f"({len(LINE.split())} words, {len(LINE)} chars) -> {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
