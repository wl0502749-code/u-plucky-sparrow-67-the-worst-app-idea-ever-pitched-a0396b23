#!/usr/bin/env python3
"""The Worst App Idea Ever Pitched.

Writes a single-sentence pitch for the worst, most useless app
imaginable to /output/entry.txt (1-240 characters, UTF-8).
"""

import os

PITCH = (
    "FridgeLight livestreams your fridge interior 24/7 so you can finally "
    "see whether the light really goes off when the door closes \u2014 "
    "humanity\u2019s oldest unanswered question, now in 4K."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)
    print(PITCH)


if __name__ == "__main__":
    main()
