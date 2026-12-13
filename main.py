"""Gate: write exactly one line (<=160 chars) to /output/entry.txt.

The line gives a single exact Bitcoin USD price for next Friday
(18 Dec 2026) plus one concrete reason for that pin.
"""

import os

MAX = 160
LINE = (
    "$47,850 next Friday: monthly options expiry will pin BTC to max pain "
    "while thin liquidity and extreme fear keep every relief rally sold."
)


def check(line):
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= MAX, f"entry must be 1..{MAX} chars, got {len(line)}"
    assert line.strip() and line == line.strip(), "entry must not be blank or padded"
    assert line.count("$") == 1, "entry must carry exactly one USD price"


def main():
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
