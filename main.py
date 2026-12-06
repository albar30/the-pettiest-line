#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

Writes a single line (at most 140 characters) naming the pettiest thing a
piece of software has ever done to a person, to /output/entry.txt.

The line was picked after a short review round: it beats the obvious
complaints (sliding buttons, reopened tabs, 99% progress bars) by stacking
two small betrayals in one sentence -- the app interrupts the song to
advertise that very song, then cannot even resume the right one.
"""

import os

LINE = (
    "My music app paused my song to play an ad for the song it just paused"
    " — then resumed a different song."
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry() -> str:
    """Write the line to /output/entry.txt and verify it landed intact."""
    text = LINE.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} characters, must be 1-140")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise ValueError("entry.txt does not match the line")
    return written


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
