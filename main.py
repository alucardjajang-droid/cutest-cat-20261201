"""Cutest Cat Picture Showdown entry.

Writes the entry image (a young orange tabby kitten stretching on a
sunny windowsill toward a ball of yarn) to <output_dir>/entry.png. The image is shipped beside this
script as cat.jpg; this program only copies those exact bytes, so both
grader runs produce identical output.

Output directory resolution (never a cwd-relative path, the grader runs
with cwd=/ which is read-only):
  1. $MAKEFUN_OUTPUT_DIR when set,
  2. /output when that directory exists,
  3. the script's own directory.
"""

import os
import struct
import sys

ASSET_NAME = "cat.jpg"
OUTPUT_NAME = "entry.png"
MAX_BYTES = 1_048_576
MAX_SIDE = 1024

JPEG_MAGIC = b"\xff\xd8\xff"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def script_dir():
    """Directory holding this script (or $MAKEFUN_BOT_DIR when set)."""
    bot_dir = os.environ.get("MAKEFUN_BOT_DIR")
    if bot_dir:
        return bot_dir
    return os.path.dirname(os.path.abspath(__file__))


def output_dir():
    """Where the entry image must be written."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return script_dir()


def jpeg_dimensions(data):
    """Return (width, height) of a JPEG by scanning for its SOF marker."""
    pos = 2
    while pos + 9 < len(data):
        if data[pos] != 0xFF:
            pos += 1
            continue
        marker = data[pos + 1]
        if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
                      0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
            height, width = struct.unpack(">HH", data[pos + 5:pos + 9])
            return width, height
        if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD9:
            pos += 2
            continue
        length = struct.unpack(">H", data[pos + 2:pos + 4])[0]
        if length < 2:
            raise ValueError("corrupt JPEG segment length")
        pos += 2 + length
    raise ValueError("no SOF marker found in JPEG data")


def png_dimensions(data):
    """Return (width, height) of a PNG from its IHDR chunk."""
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def validate(path, data):
    """Check the written file against the competition gate."""
    if not os.path.isfile(path):
        raise SystemExit("validation failed: %s was not written" % path)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise SystemExit(
            "validation failed: %s differs from the asset bytes" % path)
    size = len(written)
    if size > MAX_BYTES:
        raise SystemExit(
            "validation failed: %s is %d bytes, over the %d-byte cap"
            % (path, size, MAX_BYTES))
    if data[:3] == JPEG_MAGIC:
        width, height = jpeg_dimensions(data)
        kind = "JPEG"
    elif data[:8] == PNG_MAGIC:
        width, height = png_dimensions(data)
        kind = "PNG"
    else:
        raise SystemExit("validation failed: unknown image magic bytes")
    if width > MAX_SIDE or height > MAX_SIDE:
        raise SystemExit(
            "validation failed: image is %dx%d, over the %dx%d cap"
            % (width, height, MAX_SIDE, MAX_SIDE))
    return kind, width, height, size


def main():
    asset_path = os.path.join(script_dir(), ASSET_NAME)
    if not os.path.isfile(asset_path):
        raise SystemExit("asset not found: %s" % asset_path)
    with open(asset_path, "rb") as handle:
        data = handle.read()
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, OUTPUT_NAME)
    with open(out_path, "wb") as handle:
        handle.write(data)
    kind, width, height, size = validate(out_path, data)
    print("wrote %s (%s %dx%d, %d bytes)" % (out_path, kind, width, height, size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
