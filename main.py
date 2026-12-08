#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes a single line, spoken in the CAPTCHA's own voice, to
/output/entry.txt. The joke: the machine is faintly smug that the
robots breeze through its test while the human is stuck on attempt
three — and still has to ask, politely, for the crosswalks.
"""

import os

LINE = (
    "Funny thing: the robots pass this in 0.4 seconds. "
    "You're on attempt three. "
    "Please select all the crosswalks, human."
)


def main() -> None:
    # The gate allows 1-200 characters; refuse to write a line that
    # would fail it, rather than silently submitting an invalid entry.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, gate is 1-200"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
