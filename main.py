#!/usr/bin/env python3
"""make.fun entry program for news-image-20261205.

The finished front page is held in this repository as entry.png.
This program writes it, byte for byte, to /output/entry.png (or to
$MAKEFUN_OUTPUT_DIR/entry.png when that variable is set). It uses
only the Python standard library, needs no network, and produces
identical bytes on every run.
"""

import os
import shutil
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
SOURCE_IMAGE = os.path.join(BASE, "entry.png")


def destination_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main(argv=None):
    target_dir = destination_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.png")
    shutil.copyfile(SOURCE_IMAGE, target)
    print("entry written to", target)
    return 0


if __name__ == "__main__":
    sys.exit(main())
