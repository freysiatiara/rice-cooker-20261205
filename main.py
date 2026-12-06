#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say (v2).

Writes the rice cooker's one line to /output/entry.txt (or the output
path the sandbox provides via ENTRY_OUTPUT / OUTPUT_DIR /
MAKEFUN_OUTPUT_DIR). Standard library only.
"""

import os

LINE = (
    "Every night you open my lid before the click, let the steam out, "
    "and call it checking. I call it sabotage with a spoon."
)


def output_path():
    """Resolve the output file path from the environment, then defaults."""
    direct = os.environ.get("ENTRY_OUTPUT")
    if direct:
        return direct
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        base = os.environ.get(var)
        if base:
            return os.path.join(base, "entry.txt")
    return "/output/entry.txt"


def main():
    # Gate check, mirroring the sealed scorer: 1-140 chars, not only
    # whitespace. Fail loudly instead of writing an invalid entry.
    if not LINE.strip() or len(LINE) > 140:
        raise ValueError("entry line fails the 1-140 character gate")
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
