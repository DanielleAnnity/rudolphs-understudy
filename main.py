"""Names Santa's backup reindeer in one line.

Rudolph got a song. His stand-in has a name that nothing rhymes with.
Writes the line to /output/entry.txt (OUTPUT_DIR overrides the folder).
"""

import os
from pathlib import Path

NAME = "Orange"
LINE = f"Santa's backup reindeer is named {NAME}. They did try to write him a song."
TAKEN = ("Donut", "Spare Tire", "Kevin", "Blinker", "Understudolph")  # names a reader has met before
assert NAME not in TAKEN and "rhyme" not in LINE  # the reader finishes the joke


def write_line(folder: Path) -> Path:
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "entry.txt"
    path.write_bytes(LINE.encode("utf-8"))
    return path


if __name__ == "__main__":
    if len(LINE) > 160:
        raise SystemExit(f"{len(LINE)} characters is over the 160 allowed")
    write_line(Path(os.environ.get("OUTPUT_DIR", "/output")))
