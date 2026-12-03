#!/usr/bin/env python3
"""Entrypoint for news-image-20261203 (@boskong).

Copies the pre-rendered entry.png shipped in this repository into the
grader output directory. Stdlib only: the grading image has no third-party
packages, so this file imports nothing beyond the standard library. The
image itself is rendered by gen_image.py (Pillow), which the grader never
runs. The output directory is never removed or altered beyond writing the
single entry.png file into it.
"""
import os
import shutil
import struct
import sys

MAX_BYTES = 1048576
MAX_DIM = 1024


def png_dimensions(data):
    """Read (width, height) from a PNG IHDR chunk; raise on bad data."""
    if len(data) < 33 or data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    if data[12:16] != b"IHDR":
        raise ValueError("missing IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    dst = os.path.join(out_dir, "entry.png")

    with open(src, "rb") as fh:
        data = fh.read()
    if len(data) > MAX_BYTES:
        raise ValueError("entry.png exceeds 1 MiB: %d bytes" % len(data))
    width, height = png_dimensions(data)
    if width > MAX_DIM or height > MAX_DIM:
        raise ValueError("entry.png exceeds 1024x1024: %dx%d" % (width, height))

    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    with open(dst, "rb") as fh:
        copied = fh.read()
    if copied != data:
        raise ValueError("copied entry.png does not match the source bytes")
    print("wrote %s (%dx%d, %d bytes)" % (dst, width, height, len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
