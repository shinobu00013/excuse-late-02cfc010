"""One-line excuse generator for the make.fun bounty.

Writes exactly one line of text (max 120 characters) to /output/entry.txt:
the funniest, most human, most original excuse for being late.
Standard library only, deterministic, no network, no input files.
"""

import os

EXCUSE = "I told my bed 'five more minutes' at 7am and woke up in a negotiation I clearly lost."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
