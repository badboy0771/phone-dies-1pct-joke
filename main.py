#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest.

Writes exactly one line -- a single joke about the moment a phone hits
1% battery and dies -- to /output/entry.txt.

The joke is one sentence, no trailing newline, and between 100 and 140
characters, so it passes the gate (UTF-8, 1-140 characters) with room
to spare. The file is written directly to its destination and chmod'ed
0644, because the grader runs as a different user and must be able to
read it.
"""

import os
import sys

# The joke, built from three beats so the punchline lands in one breath:
# the phone does not simply die, it puts on a show -- and the show ends
# at the worst possible second, the moment the charger is finally found.
_JOKE_PARTS = (
    "My phone at 1% doesn't die \u2014 it performs: ",
    "screen dimming, apps freezing, then a dramatic blackout ",
    "right as I finally find the charger.",
)

OUTPUT = "/output/entry.txt"


def build_line() -> str:
    """Join the beats into the single joke line and validate it."""
    line = "".join(_JOKE_PARTS).strip()
    if "\n" in line or "\r" in line:
        raise ValueError("joke must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"joke is {len(line)} chars, must be 1-140")
    if not line.strip():
        raise ValueError("joke must not be blank")
    return line


def write_entry(line: str) -> None:
    """Write the line straight to its destination, readable by all."""
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8", newline="") as f:
        f.write(line)
        f.flush()
        os.fsync(f.fileno())
    os.chmod(OUTPUT, 0o644)


def verify_entry(expected: str) -> None:
    """Read the file back and confirm it holds exactly the joke."""
    with open(OUTPUT, "r", encoding="utf-8", newline="") as f:
        actual = f.read()
    if actual != expected:
        raise RuntimeError("entry.txt does not match the joke")
    if oct(os.stat(OUTPUT).st_mode & 0o777) != "0o644":
        raise RuntimeError("entry.txt is not mode 0644")


def main() -> int:
    line = build_line()
    write_entry(line)
    verify_entry(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
