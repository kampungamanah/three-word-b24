"""Rollback Failed Too — a three-word outage alert with a sting.

The bounty asks for a program that emits a single line: three words
of production-outage alert, then the reason in parentheses, all
within 140 characters. This module writes that line to
/output/entry.txt and refuses to write anything that breaks the
form — wrong word count before the parenthesis, a missing closing
bracket, or an over-length line all raise before any file appears.
"""

import os

# The alert itself. "Rollback Failed Too" is the worst sentence an
# on-call engineer can read: the escape hatch is on fire. The
# parenthesis twists it once more — a rollback is regret with a
# deploy button, and here even the regret has crashed.
ALERT = "Rollback Failed Too (even regret crashed)"

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140
REQUIRED_WORDS = 3


def check_form(line: str) -> None:
    """Raise ValueError unless `line` matches the bounty form."""
    if not line or line != line.strip():
        raise ValueError("alert must be one trimmed line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"alert is {len(line)} chars, limit is {MAX_CHARS}")
    head, sep, tail = line.partition("(")
    if not sep or not tail.endswith(")"):
        raise ValueError("alert needs a parenthetical reason")
    words = head.split()
    if len(words) != REQUIRED_WORDS:
        raise ValueError(f"expected {REQUIRED_WORDS} words, got {len(words)}")
    if not tail[:-1].strip():
        raise ValueError("parenthetical reason must not be empty")


def main() -> None:
    check_form(ALERT)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ALERT)


if __name__ == "__main__":
    main()
