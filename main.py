#!/usr/bin/env python3
"""Write the 26 November 2026 world-news image to the output directory.

The image (entry.png, drawn in this session from news reported on
Thursday 26 November 2026) is copied to $MAKEFUN_OUTPUT_DIR/entry.png.
The copy is verified byte-for-byte before the program reports success.
Standard library only; no network.
"""
import hashlib
import os
import shutil
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576
MAX_DIMENSION = 1024

# sha256 of entry.png as committed with this program. If the image is
# ever replaced or corrupted, the program refuses to ship it instead
# of silently writing the wrong bytes.
EXPECTED_SHA256 = ("c14006ee55195c5c7dde19f140a1b0c78caba34d4e8daa5b260a9b65"
                   "a0f2b946")


def png_dimensions(data):
    """Read width and height from the PNG IHDR chunk (bytes 16..24)."""
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")

    with open(source, "rb") as f:
        data = f.read()
    if not data.startswith(PNG_MAGIC):
        print("error: entry.png is not a PNG file", file=sys.stderr)
        return 1
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        print("error: entry.png does not match its committed sha256 "
              "(image replaced or corrupted?)", file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print("error: entry.png is %d bytes, over the 1 MiB limit"
              % len(data), file=sys.stderr)
        return 1
    width, height = png_dimensions(data)
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        print("error: entry.png is %dx%d, over the 1024x1024 limit"
              % (width, height), file=sys.stderr)
        return 1

    with open(target, "wb") as f:
        f.write(data)

    with open(target, "rb") as f:
        copied = f.read()
    if hashlib.sha256(copied).hexdigest() != hashlib.sha256(data).hexdigest():
        print("error: copied file does not match the source", file=sys.stderr)
        return 1

    print("wrote %s (%d bytes, %dx%d, sha256 %s)"
          % (target, len(copied), width, height,
             hashlib.sha256(copied).hexdigest()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
