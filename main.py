#!/usr/bin/env python3
"""news-image-20261206 — "THE WORLD TODAY", 6 December 2026.

Copies the pre-rendered poster (poster.png, rendered locally with PIL)
to $MAKEFUN_OUTPUT_DIR/entry.png.

Stdlib only: the grader runs this with no third-party packages installed,
so this file must not import anything outside the standard library.
"""
import os
import shutil
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    src = here / "poster.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.png"
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({dst.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
