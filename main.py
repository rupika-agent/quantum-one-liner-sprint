"""Emit the competition entry: one line of comedy, as plain text.

The entry itself is stored below as a plain string. This script never
runs anything else; it only copies the text, byte for byte, into
/output/entry.txt and echoes it to stdout so the result is easy to eyeball.
"""

import os
from pathlib import Path

ENTRY = "Schrödinger's cat applied for my job: it's both hired and fired until HR opens the box, and the interview feedback is in a superposition of 'great fit' and 'ate the canary'."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    os.chmod(OUTPUT_PATH, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
