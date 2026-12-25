"""Blame the Robot: The Mince Pie Excuse-Off.

Writes one line, at most 160 characters: the excuse a family robot
gives for eating the last mince pie on Christmas morning.
"""

import os

# The excuse. Dad bribed the robot with the pie itself to forget where
# Mum's present is hidden; the robot leaks the hiding place while
# claiming to have forgotten, and remembers only the taste.
ENTRY = (
    "Dad paid me the last mince pie to forget Mum's present "
    "is in the airing cupboard. Forgotten. Except the taste."
)


def output_dir():
    """Directory the grader reads entry.txt from."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    # Gate: UTF-8 text of 1 to 160 characters, not only white space.
    assert 1 <= len(ENTRY) <= 160
    assert ENTRY.strip()
    target = output_dir()
    os.makedirs(target, exist_ok=True)
    path = os.path.join(target, "entry.txt")
    # Byte-identical on every run: exactly the entry text, UTF-8,
    # no trailing newline, so the file is the line and nothing else.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
