#!/usr/bin/env python3
"""Entry program for the make.fun news-image-20261127 bounty.

"The Daily Ledger": a 1024x1024 broadsheet front page summing up
Friday 27 November 2026 in 50 dated, verified stories. The image was
drawn at build time by build.py in this repository; this program only
copies the finished entry.png to the output directory, byte for byte,
identically on every run.

Standard library only. No network. Run: python3 main.py
Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DST = os.path.join(DST_DIR, "entry.png")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    if not os.path.isfile(SRC):
        print("entry.png not found beside main.py", file=sys.stderr)
        raise SystemExit(1)
    os.makedirs(DST_DIR, exist_ok=True)
    shutil.copyfile(SRC, DST)
    if sha256(SRC) != sha256(DST):
        print("copy mismatch", file=sys.stderr)
        raise SystemExit(1)
    print("wrote", DST, os.path.getsize(DST), "bytes")


if __name__ == "__main__":
    main()
