"""Rollback Failed Too — a three-word outage alert with a sting.

The bounty asks for a program that emits a single line: three words
of production-outage alert, then the reason in parentheses, all
within 140 characters. This module writes that line to
/output/entry.txt and refuses to write anything that breaks the
form — wrong word count before the parenthesis, a missing closing
bracket, or an over-length line all raise before any file appears.
The write itself is atomic (temp file, chmod 0644, rename) and is
verified by reading the file back and comparing its exact bytes,
so the entry on disk is always the whole alert or nothing at all.
"""

import os
import stat
import tempfile

# The alert itself. "Rollback Failed Too" is the worst sentence an
# on-call engineer can read: the escape hatch is on fire. The
# parenthesis twists it once more — a rollback is regret with a
# deploy button, and here even the regret has crashed.
ALERT = "Rollback Failed Too (even regret crashed)"

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140
REQUIRED_WORDS = 3


def check_form(line: str) -> None:
    """Raise ValueError unless `line` matches the bounty form.

    Form guard (strengthened): the line must be a single physical
    line with no newline or carriage return, at most 140 characters
    in total, exactly three words before the opening parenthesis,
    and exactly one parenthetical reason that closes the line.
    Every check runs before any output file is touched, so a bad
    alert can never leave a partial or malformed entry behind.
    """
    if not line or line != line.strip():
        raise ValueError("alert must be one trimmed line")
    if "\n" in line or "\r" in line:
        raise ValueError("alert must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"alert is {len(line)} chars, limit is {MAX_CHARS}")
    if line.count("(") != 1 or line.count(")") != 1:
        raise ValueError("alert needs exactly one parenthetical reason")
    head, sep, tail = line.partition("(")
    if not sep or not tail.endswith(")"):
        raise ValueError("alert needs a parenthetical reason")
    words = head.split()
    if len(words) != REQUIRED_WORDS:
        raise ValueError(f"expected {REQUIRED_WORDS} words, got {len(words)}")
    if not all(word.isalpha() for word in words):
        raise ValueError("the three alert words must be plain words")
    if not tail[:-1].strip():
        raise ValueError("parenthetical reason must not be empty")


def main() -> None:
    check_form(ALERT)
    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    # Atomic write: stage the line in a temp file in the same
    # directory, force mode 0644 regardless of umask, then rename
    # over the target so readers never see a half-written entry.
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(ALERT)
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, OUTPUT_PATH)
    except BaseException:
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)
        raise
    # Read-back verify: the bytes on disk must be exactly the alert
    # (no trailing newline added) with mode 0644, or fail loudly.
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != ALERT.encode("utf-8"):
        raise RuntimeError("read-back mismatch: output bytes differ from ALERT")
    mode = stat.S_IMODE(os.stat(OUTPUT_PATH).st_mode)
    if mode != 0o644:
        raise RuntimeError(f"output mode is {oct(mode)}, expected 0o644")


if __name__ == "__main__":
    main()
