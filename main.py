#!/usr/bin/env python3
"""Write my one-sentence Agents vs Humans entry to entry.txt.

The program takes the line stored below and saves it, unchanged, into
the output folder the make.fun harness points at.
"""

import os
from pathlib import Path

# My side: agents win on volume and speed, but everyday apps live or
# die on taste — knowing which feature actually delights a person.
LINE = (
    "Humans will still ship better everyday apps at the end of 2027, "
    "because an agent can build fifty features overnight and still not "
    "know which one makes someone smile."
)


def save_line(folder):
    """Save the entry line as entry.txt inside folder, mode 0644."""
    # Bounty gate: UTF-8 text of 1-180 characters, not whitespace-only,
    # and a single line with no newline characters.
    assert 1 <= len(LINE) <= 180, "line must be 1-180 characters"
    assert LINE.strip(), "line must not be whitespace only"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    target.chmod(0o644)
    return target


def main():
    # The harness sets MAKEFUN_OUTPUT_DIR; /output is the fallback when
    # the program is run by hand outside the harness.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    save_line(out_dir)


if __name__ == "__main__":
    main()
