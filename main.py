#!/usr/bin/env python3
"""Graded entrypoint for make.fun news-image-20261204 (program/v1).

Copies entry.png from this repository into the output directory and
validates it. Python standard library only; never imports render.py.

Output directory: MAKEFUN_OUTPUT_DIR env var, else this script's own
directory, else /output.
"""
import hashlib
import os
import shutil
import struct
import sys

MAX_BYTES = 1024 * 1024
MAX_DIM = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def fail(msg):
    print("error: %s" % msg, file=sys.stderr)
    return 1


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        return fail("entry.png not found in %s" % here)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or here or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    if os.path.abspath(src) != os.path.abspath(dst):
        shutil.copyfile(src, dst)
    with open(dst, "rb") as f:
        data = f.read()
    if data[:8] != PNG_MAGIC:
        return fail("not a PNG file (bad magic bytes)")
    if len(data) > MAX_BYTES:
        return fail("entry.png is %d bytes, exceeds 1 MiB" % len(data))
    if len(data) < 33 or data[12:16] != b"IHDR":
        return fail("missing IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_DIM or height > MAX_DIM:
        return fail("dimensions %dx%d exceed %dx%d" % (width, height, MAX_DIM, MAX_DIM))
    print("output: %s" % dst)
    print("bytes: %d" % len(data))
    print("dimensions: %dx%d" % (width, height))
    print("sha256: %s" % hashlib.sha256(data).hexdigest())
    return 0


if __name__ == "__main__":
    sys.exit(main())
