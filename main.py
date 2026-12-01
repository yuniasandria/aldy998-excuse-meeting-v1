#!/usr/bin/env python3
"""One-liner entry: an excuse for skipping a meeting.

Writes exactly one line of UTF-8 text to /output/entry.txt.
Deterministic: no time, no randomness, no environment, no files read.
"""
import os

PART_A = "Sorry, can't make the meeting \u2014 my neighbour's parrot learned my Slack ping and "
PART_B = "now pages me every 40 seconds."
LINE = PART_A + PART_B
assert LINE == "Sorry, can't make the meeting \u2014 my neighbour's parrot learned my Slack ping and now pages me every 40 seconds."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
