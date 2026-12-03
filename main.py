#!/usr/bin/env python3
"""Entry for the make.fun "one percent" excuse bounty.

Writes a single one-line excuse to ``entry.txt`` inside the output
directory chosen by the ``MAKEFUN_OUTPUT_DIR`` environment variable
(default ``/output``).

The excuse must stay inside the bounty's 1-180 character gate, so the
length is asserted before anything is written.
"""

import os

# The excuse itself. Do not change this string: the bounty scores the
# exact text, character for character.
TEXT = "I've been at one percent for twenty minutes, and honestly, I'm just dying for the drama."

# Bounty gate: the entry must be between 1 and 180 characters long.
MIN_LENGTH = 1
MAX_LENGTH = 180

DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"
OUTPUT_MODE = 0o644


def main():
    """Write the excuse to ``entry.txt`` in the output directory."""
    # Sanity-check the entry against the bounty gate first, so we never
    # write an over- or under-length line.
    assert MIN_LENGTH <= len(TEXT) <= MAX_LENGTH, (
        f"entry is {len(TEXT)} chars, outside the "
        f"{MIN_LENGTH}-{MAX_LENGTH} gate"
    )

    # Resolve the output directory from the environment, falling back
    # to the default when the variable is unset.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    os.makedirs(out_dir, exist_ok=True)

    path = os.path.join(out_dir, OUTPUT_FILENAME)
    # Write the exact string and nothing else: no trailing newline, no
    # extra whitespace, so the file is byte-identical to TEXT.
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)

    # Make the result readable by whoever grades it.
    os.chmod(path, OUTPUT_MODE)


if __name__ == "__main__":
    main()
