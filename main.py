#!/usr/bin/env python3
"""Loaf Achieved entry: deliver the finished picture to the output folder.

The artwork (entry.png, sitting beside this file) was rendered during the
build session. At grading time this program only copies those exact bytes
to the destination and proves the copy is whole: PNG signature, size cap,
and a SHA-256 match between source and destination. Standard library only,
so it runs in a bare sandbox with no image packages installed.
"""

import hashlib
import os
import shutil
import struct
import sys
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
BYTE_CAP = 1_048_576
EDGE_CAP = 1024
PICTURE_NAME = "entry.png"


def digest_of(path):
    """SHA-256 hex digest of a file, read in modest chunks."""
    hasher = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65_536), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def pick_destination(argv):
    """Where the picture must land.

    An explicit first argument wins; otherwise the MAKEFUN_OUTPUT_DIR
    environment variable; otherwise the harness default, /output.
    """
    if len(argv) > 1 and argv[1]:
        return Path(argv[1])
    from_env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if from_env:
        return Path(from_env)
    return Path("/output")


def check_picture(path):
    """Raise unless `path` is a whole, in-cap PNG. Returns its digest."""
    size = path.stat().st_size
    if size == 0 or size > BYTE_CAP:
        raise SystemExit(f"{path} is {size} bytes, outside 1..{BYTE_CAP}")
    with open(path, "rb") as handle:
        head = handle.read(24)
    if head[: len(PNG_MAGIC)] != PNG_MAGIC or head[12:16] != b"IHDR":
        raise SystemExit(f"{path} does not start with a PNG signature + IHDR")
    # IHDR stores width and height as big-endian uint32 at bytes 16..24.
    width, height = struct.unpack(">II", head[16:24])
    if not (0 < width <= EDGE_CAP and 0 < height <= EDGE_CAP):
        raise SystemExit(f"{path} is {width}x{height}, over the {EDGE_CAP}px cap")
    return digest_of(path)


def main(argv):
    here = Path(__file__).resolve().parent
    source = here / PICTURE_NAME
    if not source.is_file():
        raise SystemExit(f"missing artwork beside main.py: {source}")

    expected = check_picture(source)

    folder = pick_destination(argv)
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / PICTURE_NAME
    shutil.copyfile(source, target)

    landed = check_picture(target)
    if landed != expected:
        raise SystemExit(
            f"copy mismatch: source {expected} but wrote {landed} to {target}"
        )
    print(f"wrote {target} ({target.stat().st_size} bytes, sha256 {landed})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
