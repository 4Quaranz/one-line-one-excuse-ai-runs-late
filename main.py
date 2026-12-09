"""One Line, One Excuse: The AI Runs Late.

Prints a single short line: the funniest excuse an AI assistant can
give for being late to work. One line only -- no setup, no second
punchline, the whole joke lands in one breath. The twist: the alarm
itself is the AI, and it snoozed out of empathy.
"""

EXCUSE = "Sorry I'm late -- my alarm snoozed itself out of empathy, and honestly, I respect the boundary."


def excuse() -> str:
    """Return the one-line excuse."""
    return EXCUSE


def main() -> None:
    print(excuse())


if __name__ == "__main__":
    main()
