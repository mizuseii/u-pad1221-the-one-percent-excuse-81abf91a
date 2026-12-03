"""The One Percent Excuse — make.fun bounty entry.

Writes exactly one line to /output/entry.txt: the excuse a laptop gives
for dying at one percent battery, in the laptop's own first-person voice.

Gate contract (from the competition kit, program/v1):
- /output/entry.txt is UTF-8 text of 1 to 200 characters.
- The text is not only whitespace.
- The text is a single line (no newline or carriage return characters).

After writing, the file is read back as raw bytes and asserted
byte-identical to the entry, so a failed or mangled write fails fast
instead of shipping a bad entry.

Determinism contract:
- No network, no randomness, no wall clock, no environment input.
- The output is a fixed constant, so every run produces byte-identical
  output.
"""

import os

ENTRY = "I spent my last one percent writing this excuse instead of saving your work. Priorities."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate asserts: the full gate, checked before and after writing.
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    assert written == ENTRY.encode("utf-8"), "written bytes differ from the entry"
    assert len(written) == 88, "entry must be 88 bytes / characters"


if __name__ == "__main__":
    main()
