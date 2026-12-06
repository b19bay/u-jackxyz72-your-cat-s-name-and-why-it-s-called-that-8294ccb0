"""Your Cat's Name and Why It's Called That — make.fun entry program.

Writes the competition entry to entry.txt in MAKEFUN_OUTPUT_DIR.
The entry is one line of at most 280 characters.
"""

import os
import sys

ENTRY = "His name is Password, because I have typed him 47 times a day for three years and he still will not let me in."
MIN_CHARS = 1
MAX_CHARS = 280


def main():
    line = ENTRY
    if "\n" in line:
        raise SystemExit("entry must be a single line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise SystemExit("entry outside the character gate")
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as handle:
        if handle.read() != line:
            raise SystemExit("entry.txt round-trip mismatch")
    return 0


if __name__ == "__main__":
    sys.exit(main())
