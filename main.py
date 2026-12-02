#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes a single one-line excuse for turning up late to work to
/output/entry.txt. The excuse lives in one constant so its length
can be checked before anything is written out.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 the elevator stalled between floors, and the "
    "maintenance log now officially lists me as its 8:47 safety inspection."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 159


def main() -> None:
    if not 1 <= len(EXCUSE) <= MAX_CHARS:
        raise SystemExit(
            f"excuse is {len(EXCUSE)} characters, must be 1-{MAX_CHARS}"
        )
    if not EXCUSE.strip():
        raise SystemExit("excuse must not be blank")
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)
    # The grader collects the output as another user, so the file
    # itself must be world-readable. Never chmod /output: the
    # directory is owned by root in the sandbox and that fails.
    os.chmod(OUTPUT_PATH, 0o644)
    # Read it back and confirm the file holds exactly the line, so a
    # partial write can never pass silently.
    with open(OUTPUT_PATH, encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != EXCUSE:
        raise SystemExit("entry.txt does not match the excuse")


if __name__ == "__main__":
    main()
