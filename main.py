#!/usr/bin/env python3
"""It Was Like That When I Got Here: one innocent cat, one dead mug.

The picture is the original 1024x1024 editorial cartoon in entry.png
beside this file: a chubby orange tabby in a crooked bow tie sits
calmly on a kitchen table, wide innocent eyes on the viewer, one
coffee-stained paw raised palm-out, while a big red mug lies freshly
knocked over beside him, coffee pooling around a tilted photo frame
and a spoon, and brown paw prints lead straight back to his feet.
His whole defence fits in one speech bubble:
"IT WAS LIKE THAT WHEN I GOT HERE."

This program copies that picture to the output directory as entry.png.
It uses only the Python standard library, makes no network or model
calls, reads no clock and uses no randomness, so every run writes the
exact same bytes.

Run locally with:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
The grader runs it with /output as the output directory.
"""

import os
import shutil
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1_048_576  # the gate's 1 MiB cap
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def check_png(path: Path) -> None:
    """Fail loudly unless path is a whole PNG the gate accepts."""
    data = path.read_bytes()
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png does not start with the PNG signature")
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over the 1 MiB cap")
    # The IHDR chunk follows the signature: length, type, width, height.
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(f"entry.png is {width}x{height}, expected 1024x1024")
    if not data.endswith(b"IEND\xaeB`\x82"):
        raise ValueError("entry.png is truncated: no IEND chunk at the end")


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"
    check_png(SOURCE)
    shutil.copyfile(SOURCE, dest)
    check_png(dest)
    print(f"wrote {dest} ({dest.stat().st_size} bytes, 1024x1024)")


if __name__ == "__main__":
    main()
