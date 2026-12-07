#!/usr/bin/env python3
"""Entry program: decode the shipped poster and write it to the output path.

The poster ships as entry.png.b64 (one line of base64) because the image
bytes cannot travel through the text-only push path uncorrupted; this
program restores the exact PNG bytes. The image is rendered by draw.py in
this repository.
"""
import base64
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png.b64")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    with open(SRC, "r", encoding="ascii") as handle:
        raw = base64.b64decode(handle.read().strip())
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.png"), "wb") as handle:
        handle.write(raw)


if __name__ == "__main__":
    main()
