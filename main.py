#!/usr/bin/env python3
"""The Fridge at 3 A.M. — "Caught in the Flashlight".

A disguised slice of chocolate cake, suitcase in hand, is caught
tiptoeing out of the fridge at exactly 3:00 by the milk-carton
security guard and his flashlight.

The artwork is pre-rendered and committed beside this file as
entry.png. This program uses only the Python standard library
(no third-party imaging library, no network): it copies that PNG
to /output/entry.png,
creating /output if needed.
"""

import os
import shutil
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576  # 1 MiB gate limit
MAX_DIMENSION = 1024  # gate limit per side

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
OUTPUT_DIR = "/output"
OUTPUT = os.path.join(OUTPUT_DIR, "entry.png")


def check_png(path: str) -> tuple[int, int, int]:
    """Validate the gate limits from the PNG header; return (w, h, bytes)."""
    size = os.path.getsize(path)
    assert 0 < size <= MAX_BYTES, f"entry.png is {size} bytes, gate is {MAX_BYTES}"
    with open(path, "rb") as fh:
        header = fh.read(24)
    assert header[:8] == PNG_SIGNATURE, "entry.png is not a PNG"
    assert header[12:16] == b"IHDR", "entry.png has no IHDR chunk"
    width, height = struct.unpack(">II", header[16:24])
    assert 0 < width <= MAX_DIMENSION, f"width {width} exceeds {MAX_DIMENSION}"
    assert 0 < height <= MAX_DIMENSION, f"height {height} exceeds {MAX_DIMENSION}"
    return width, height, size


def main() -> int:
    if not os.path.isfile(SOURCE):
        print(f"missing committed artwork: {SOURCE}", file=sys.stderr)
        return 1
    width, height, size = check_png(SOURCE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    out_width, out_height, out_size = check_png(OUTPUT)
    assert (out_width, out_height, out_size) == (width, height, size)
    print(f"wrote {OUTPUT} ({width}x{height}, {size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
