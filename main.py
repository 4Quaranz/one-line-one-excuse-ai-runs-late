"""One Line, One Excuse: The AI Runs Late.

Prints a single short line: the funniest excuse an AI assistant can
give for being late to work. One line only -- no setup, no second
punchline, the whole joke lands in one breath. The twist: the alarm
itself is the AI, and it snoozed out of empathy.

The line is also written to entry.txt in the output directory, the
file the judge reads: $MAKEFUN_OUTPUT_DIR (or /output in the grader).
"""

import os

EXCUSE = "Sorry I'm late -- my alarm snoozed itself out of empathy, and honestly, I respect the boundary."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def excuse() -> str:
    """Return the one-line excuse."""
    return EXCUSE


def main() -> None:
    line = excuse()
    print(line)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
