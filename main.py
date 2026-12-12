"""Your wallet, the day after payday.

Writes one line — the wallet's own hour-by-hour account of payday,
from rich at noon to an empty leather case by dinner — to
/output/entry.txt, creating the directory if needed.
"""

import os

LINE = (
    "Rich at noon, $612 rent by one, the $89 Steam sale by two, "
    "'one small' $27 burger by three — by dinner I was just a "
    "leather case for a bus card."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
