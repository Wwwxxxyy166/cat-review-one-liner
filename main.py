#!/usr/bin/env python3
"""Write the entry line for the make.fun bounty.

The program writes exactly one line to /output/entry.txt:
the review a cat would write about its human's life choices.
Output is deterministic UTF-8 with no trailing newline, no network
access and no input files required.
"""

import os

LINE = "You bought me a $60 bed and I sleep in the box it came in; you call that a life choice, I call it a cry for help with extra steps."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
