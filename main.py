#!/usr/bin/env python3
"""news-image-20261205: write the entry image to the output directory.

The image (entry.png) is the entry itself: a newspaper front page summing
up the world's news of Saturday 5 December 2026. This program just copies
it to $MAKEFUN_OUTPUT_DIR/entry.png (default /output), so both grading
runs write identical bytes. Standard library only.
"""

import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> int:
    src = HERE / "entry.png"
    if not src.is_file():
        print("entry.png missing next to main.py", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out_dir / "entry.png")
    print(f"wrote {out_dir / 'entry.png'} ({src.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
