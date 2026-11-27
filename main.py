#!/usr/bin/env python3
"""Entry program for the make.fun news-image-20261127 bounty.

The repository ships the finished front-page image as entry.png.
This program checks that the bundled image is a whole, valid PNG
of the permitted size, then writes it to the output directory
with a plain direct write and confirms the written bytes match.
Only the Python standard library is used, and running the
program twice produces exactly the same bytes.
"""

import hashlib
import os
import struct
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
IMAGE_PATH = os.path.join(HERE, "entry.png")
MAX_BYTES = 1024 * 1024
MAX_SIDE = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def fail(message):
    print("entry check failed: " + message, file=sys.stderr)
    raise SystemExit(1)


def load_and_check(path):
    with open(path, "rb") as handle:
        data = handle.read()
    if not data.startswith(PNG_MAGIC):
        fail("bundled file is not a PNG")
    if len(data) > MAX_BYTES:
        fail("bundled PNG is over the 1 MiB limit")
    pos = len(PNG_MAGIC)
    width = height = None
    saw_end = False
    while pos < len(data):
        if pos + 8 > len(data):
            fail("truncated chunk header")
        size = struct.unpack(">I", data[pos:pos + 4])[0]
        kind = data[pos + 4:pos + 8]
        body_start = pos + 8
        body_end = body_start + size
        if body_end + 4 > len(data):
            fail("truncated chunk body")
        body = data[body_start:body_end]
        stored_crc = struct.unpack(">I", data[body_end:body_end + 4])[0]
        if zlib.crc32(kind + body) & 0xFFFFFFFF != stored_crc:
            fail("chunk CRC mismatch in " + kind.decode("latin-1"))
        if kind == b"IHDR":
            width, height = struct.unpack(">II", body[:8])
        if kind == b"IEND":
            saw_end = True
            pos = body_end + 4
            break
        pos = body_end + 4
    if width is None or height is None:
        fail("no IHDR chunk found")
    if width > MAX_SIDE or height > MAX_SIDE:
        fail("image is larger than 1024 by 1024")
    if not saw_end:
        fail("no IEND chunk found")
    return data, width, height


def main():
    data, width, height = load_and_check(IMAGE_PATH)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    # Plain direct write: the grader's output folder must never
    # hold a temporary file, so no staging file is created here.
    with open(out_path, "wb") as handle:
        handle.write(data)
    with open(out_path, "rb") as handle:
        written = handle.read()
    digest = hashlib.sha256(written).hexdigest()
    if digest != hashlib.sha256(data).hexdigest():
        fail("written file does not match the bundled image")
    print("wrote %s (%d bytes, %dx%d, sha256 %s)"
          % (out_path, len(written), width, height, digest))


if __name__ == "__main__":
    main()
