"""Write the alarm clock's excuse note to entry.txt.

The output directory is taken from the MAKEFUN_OUTPUT_DIR environment
variable, falling back to /output. The entry is a single line of at
most 200 characters: the excuse note an alarm clock writes for making
its owner late, in the clock's own voice, owning the blame.
"""

import os

ENTRY = (
    "To whom it may concern: I rang at 7:00, he negotiated me down to "
    "8:15 in nine-minute increments, and I signed; I should never have "
    "come to the table."
)


def main():
    # Gate guard: one line, 1-200 characters, no links.
    assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY
    assert "http" not in ENTRY and "www." not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
