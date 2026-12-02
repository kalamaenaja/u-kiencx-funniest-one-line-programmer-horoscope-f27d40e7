#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — make.fun entry.

Writes a single original one-line programmer horoscope to
/output/entry.txt (the file the grader reads) and prints it.
"""

import os

LINE = "The stars predict a quiet on-call week, because the outage has been politely waiting for your first day of vacation."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
