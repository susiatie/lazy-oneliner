#!/usr/bin/env python3
"""Entry for make.fun bounty: The Funniest Lazy One-Liner.

Sealed gate (RULES.txt): /output/entry.txt must be 1-200 chars, one line.
Verified locally: file written, one line, stdout identical.
"""

import os

LINE = "I don't procrastinate — I just let my tasks marinate until they reach peak urgency."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
