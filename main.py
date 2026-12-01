#!/usr/bin/env python3
"""One-Line Tech Roast — make.fun entry.

Writes a single roast of technology / AI to /output/entry.txt.

The line: AI aces the grand human feats, then trips over the most
pedestrian gate in software — the password-strength nag. The setup
promises genius, the snap lands on a nagging form field, and the jab
lands on the technology, never on a person.

Verified locally: the line is 133 characters (gate allows 1–160),
written with no trailing newline so the file holds exactly the line.
"""

import os

LINE = (
    "AI can pass the bar exam, write symphonies, and diagnose diseases "
    "\u2014 but it still thinks my password needs one more special character."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
