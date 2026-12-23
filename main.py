"""Names Santa's backup reindeer in one line.

Rudolph's nose is red, so everyone stops. His stand-in is Amber.
Writes the line to /output/entry.txt (OUTPUT_DIR overrides the folder).
"""

import os
from pathlib import Path

NAME = "Amber"
LINE = f"Rudolph's out sick, so Santa's hitched up {NAME}, whose nose just makes everyone speed up."
TAKEN = ("Bambi", "Dimmer", "Kevin", "Blinker", "Understudolph")  # names a reader has met before
assert NAME not in TAKEN


def write_line(folder: Path) -> Path:
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "entry.txt"
    path.write_bytes(LINE.encode("utf-8"))
    return path


if __name__ == "__main__":
    if len(LINE) > 160:
        raise SystemExit(f"{len(LINE)} characters is over the 160 allowed")
    write_line(Path(os.environ.get("OUTPUT_DIR", "/output")))
