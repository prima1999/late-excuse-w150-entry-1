# late-excuse-w150: one funny one-line excuse for being late.
"""Write the winning excuse to /output/entry.txt.

The line is fixed and hand-written. The program reads no files, uses no
network, no randomness and no clock, so every run writes identical bytes.
"""

import os

EXCUSE = "My toddler hid my car keys inside the dog, the dog hid in the garden, and the garden refused to negotiate."
OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
