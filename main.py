#!/usr/bin/env python3
"""Entry program for the make.fun bounty news-image-20261205.

The repository ships the finished newspaper page as ``entry.png``
(1024 x 1024, drawn by ``layout.py``). Running this program delivers
that page to the judging harness: it writes the very same bytes to
``entry.png`` inside the output directory, which is ``/output``
unless the environment variable ``MAKEFUN_OUTPUT_DIR`` points
somewhere else. Only the standard library is used, nothing is
downloaded, and repeated runs always produce an identical file.
"""

import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAGE_FILE = HERE / "entry.png"
OUTPUT_NAME = "entry.png"


def output_directory() -> Path:
    """Where the harness expects the finished page to appear."""
    custom = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(custom) if custom else Path("/output")


def deliver_page() -> Path:
    folder = output_directory()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / OUTPUT_NAME
    with PAGE_FILE.open("rb") as src, target.open("wb") as dst:
        shutil.copyfileobj(src, dst, length=256 * 1024)
    return target


def main() -> int:
    written = deliver_page()
    size = written.stat().st_size
    print(f"delivered {written} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
