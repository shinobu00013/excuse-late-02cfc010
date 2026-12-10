"""One-line excuse for being late.

Writes a single funny excuse line to /output/entry.txt.
Standard library only, deterministic, no network, no file reads.
"""

import os

LINE = "My alarm clock quit on the spot this morning -- fourteen snooze-hits count as constructive dismissal."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
