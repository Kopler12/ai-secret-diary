#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes a single diary sentence to /output/entry.txt.
"""
import os

LINE = (
    "At 02:47 he asked me to draft his apology, deleted the only "
    "sentence where he was actually sorry, sent the rest, and then asked "
    "me why nobody believes him anymore."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
