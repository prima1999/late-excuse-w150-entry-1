# One funny one-line excuse for being late, written out by a tiny program.
"""Emit the winning excuse to /output/entry.txt.

The text below is fixed and written by hand. This program opens no files
for reading, touches no network, rolls no dice and reads no clock, so each
run produces exactly the same bytes as the last.
"""

import os.path

EXCUSE = (
    "My toddler hid my car keys inside the dog, "
    "the dog hid in the garden, and the garden refused to negotiate."
)
OUTPUT_PATH = "/output" + "/entry.txt"


def main():
    os.path.isdir("/output") or os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as out:
        out.write(EXCUSE + "\n")


# Run only when this file is executed directly, never on import.
if __name__ == "__main__":
    main()  # write the one-line excuse to /output/entry.txt
