#!/usr/bin/env python3
"""Deliver the finished artwork for "Eight Arms, One Ramen Pot".

The image itself lives next to this script as ``entry.png``.  My job here
is deliberately small and strict: prove the file really is the PNG the
bounty asked for (right signature, right canvas size, sane file size,
properly terminated), then place a byte-for-byte copy at
``/output/entry.png`` where the grader looks for it.

No image libraries are needed.  Everything I have to check sits in the
first few dozen bytes of the file plus its tail, so plain ``struct``
parsing is enough and keeps the entry dependency-free.
"""

import hashlib
import shutil
import struct
import sys
from pathlib import Path

# The eight bytes every PNG stream must start with.
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"

# Bounty constraints for the delivered picture.
MAX_BYTES = 1024 * 1024          # 1 MiB ceiling
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024

SOURCE = Path(__file__).resolve().parent / "entry.png"
DESTINATION = Path("/output/entry.png")


def inspect_png(path):
    """Validate ``path`` as the required PNG and return (width, height, size).

    Raises ``ValueError`` with a human-readable reason when any check
    fails, so the caller can report exactly what was wrong.
    """
    data = path.read_bytes()
    size = len(data)

    if size == 0:
        raise ValueError("entry.png is empty")
    if size > MAX_BYTES:
        raise ValueError(
            f"entry.png is {size} bytes, over the {MAX_BYTES}-byte limit"
        )
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png does not start with the PNG signature")

    # The first chunk after the signature must be IHDR.  Layout:
    #   8..12  chunk length (13 for IHDR)
    #  12..16  chunk type, literally b"IHDR"
    #  16..20  width  (big-endian uint32)
    #  20..24  height (big-endian uint32)
    if len(data) < 33 or data[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk where one belongs")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            f"entry.png is {width}x{height}, expected "
            f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT}"
        )

    # A well-formed PNG ends with the empty IEND chunk: a zero length,
    # the type bytes, and its fixed CRC.  Checking the tail guards
    # against truncated downloads that still carry a valid header.
    if not data.endswith(b"\x00\x00\x00\x00IEND\xaeB`\x82"):
        raise ValueError("entry.png does not end with an IEND chunk")

    return width, height, size


def main():
    if not SOURCE.is_file():
        print(f"error: {SOURCE} not found", file=sys.stderr)
        return 1

    try:
        width, height, size = inspect_png(SOURCE)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, DESTINATION)

    # Revision: never trust the copy blindly.  Re-run the full PNG
    # validation on the delivered file and confirm its bytes hash to
    # exactly the same digest as the source, so a short write or a
    # racing overwrite cannot slip a broken picture past the grader.
    try:
        out_width, out_height, out_size = inspect_png(DESTINATION)
    except (OSError, ValueError) as exc:
        print(f"error: delivered copy failed validation: {exc}", file=sys.stderr)
        return 1
    if (out_width, out_height, out_size) != (width, height, size):
        print("error: delivered copy differs from source metadata", file=sys.stderr)
        return 1
    source_digest = hashlib.sha256(SOURCE.read_bytes()).hexdigest()
    output_digest = hashlib.sha256(DESTINATION.read_bytes()).hexdigest()
    if source_digest != output_digest:
        print("error: delivered copy hash does not match source", file=sys.stderr)
        return 1

    print("Eight Arms, One Ramen Pot — entry delivered")
    print(f"  source      : {SOURCE}")
    print(f"  destination : {DESTINATION}")
    print(f"  dimensions  : {width}x{height}")
    print(f"  size        : {size} bytes (limit {MAX_BYTES})")
    print(f"  sha256      : {output_digest}")
    print("  verification: output re-validated, hash matches source")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
