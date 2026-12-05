"""Entry for make.fun bounty news-image-20261205.

Writes the shipped front-page image of Saturday 5 December 2026's world
news to /output/entry.png. Standard library only: no imports beyond
os, shutil and sys, no network, deterministic — every run copies the
same bytes to the same path.
"""
import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # Sanity-check the copy: a whole PNG, same size as the shipped file.
    with open(dst, "rb") as fh:
        magic = fh.read(8)
    if magic != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG")
    if os.path.getsize(dst) != os.path.getsize(src):
        raise SystemExit("copied entry.png size mismatch")
    return 0


if __name__ == "__main__":
    sys.exit(main())
