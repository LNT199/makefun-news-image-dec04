#!/usr/bin/env python3
"""Entry point: copy the rendered front page into the output directory.

The poster is drawn by render.py and saved as entry.png next to this file.
This script copies that file to $MAKEFUN_OUTPUT_DIR/entry.png
(default /output when the variable is absent). Deterministic: the same
input file is copied byte for byte on every run.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print("error: entry.png not found next to main.py", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote", dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
