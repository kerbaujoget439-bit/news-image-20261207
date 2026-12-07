#!/usr/bin/env python3
"""Entry for make.fun's 'Sum up 7 December's world news in one image'.

Copies the pre-rendered poster (entry.png, in this repository) to
$MAKEFUN_OUTPUT_DIR/entry.png. Standard library only, no network, and
fully deterministic: the same bytes are written on every run.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    dst = os.path.join(out_dir, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    with open(dst, "rb") as fh:
        head = fh.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        sys.exit("entry.png is not a PNG")
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    if width > 1024 or height > 1024:
        sys.exit("entry.png exceeds 1024x1024")
    if os.path.getsize(dst) > 1048576:
        sys.exit("entry.png exceeds 1 MiB")
    print(f"wrote {dst} ({width}x{height})")


if __name__ == "__main__":
    main()
