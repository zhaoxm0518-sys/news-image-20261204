#!/usr/bin/env python3
"""make.fun news-image-20261204 entry: copy the bundled image to /output/entry.png.

Standard library only, no network. The image is shipped in this repository
as entry.png; this program places it where the harness expects it.
"""
import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576


def check_png(path):
    """Refuse anything that is not a valid PNG within the contest limits."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if head[:8] != PNG_MAGIC:
        raise ValueError("entry.png is not a PNG file")
    width, height = struct.unpack(">II", head[16:24])
    if width > 1024 or height > 1024:
        raise ValueError(f"entry.png is {width}x{height}, over the 1024x1024 limit")
    if os.path.getsize(path) > MAX_BYTES:
        raise ValueError("entry.png is over the 1 MiB limit")
    return width, height


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    width, height = check_png(SRC)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    if sha256(SRC) != sha256(dst):
        raise ValueError("copied entry.png does not match the bundled file")
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes, {width}x{height})")
    return 0


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
