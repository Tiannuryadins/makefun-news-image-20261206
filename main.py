#!/usr/bin/env python3
"""Publish the pre-rendered news poster for the 6 Dec 2026 edition.

The artwork itself is produced ahead of time and stored next to this
script as ``poster.png``. All this entry point does is place an exact,
byte-for-byte copy of that image where the make.fun runner expects it,
so the submitted artifact is precisely the poster that was reviewed.

Only the standard library is used, and the copy is a raw byte transfer,
so repeated runs always yield an identical output file.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path

POSTER_FILENAME = "poster.png"
OUTPUT_FILENAME = "entry.png"


def locate_poster() -> Path:
    """Return the path of the poster sitting beside this script."""
    here = Path(__file__).resolve().parent
    poster = here / POSTER_FILENAME
    if not poster.is_file():
        raise SystemExit(
            f"missing poster image: expected {POSTER_FILENAME} next to "
            f"this script ({here})"
        )
    if poster.stat().st_size == 0:
        raise SystemExit(f"poster image is empty: {poster}")
    return poster


def destination_folder() -> Path:
    """Resolve the output folder from the environment, defaulting to cwd."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(raw) if raw else Path(".")


def fingerprint(path: Path) -> str:
    """SHA-256 hex digest of a file, read in small chunks."""
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        while True:
            block = stream.read(1 << 20)
            if not block:
                break
            digest.update(block)
    return digest.hexdigest()


def main() -> int:
    source = locate_poster()
    out_dir = destination_folder()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / OUTPUT_FILENAME

    shutil.copyfile(source, target)

    # Sanity check: the delivered file must be an exact duplicate.
    if fingerprint(source) != fingerprint(target):
        raise SystemExit(f"copy mismatch: {target} differs from {source}")

    print(f"wrote {target} ({target.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
