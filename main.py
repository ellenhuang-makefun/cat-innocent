"""Cat Innocent entry program.

Copies the finished cat image to the output directory
as entry.png, the file the judges read.
"""

import os
import shutil
import struct


# The image lives beside this script in the repo.
HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "cat.png")


# Judges read entry.png from the output directory.
# The sandbox sets MAKEFUN_OUTPUT_DIR; default is /output.
def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


# Read width and height from the PNG IHDR chunk.
# Bytes 16..24 hold width and height, big-endian.
def png_size(path):
    with open(path, "rb") as handle:
        head = handle.read(24)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("cat.png is not a PNG file")
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    # Gate: the entry image must be 1024 by 1024.
    width, height = png_size(SOURCE)
    if (width, height) != (1024, 1024):
        raise ValueError("expected 1024x1024, got %dx%d" % (width, height))
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    target = os.path.join(out, "entry.png")
    shutil.copyfile(SOURCE, target)
    size = os.path.getsize(target)
    print("wrote %s (%d bytes, %dx%d)" % (target, size, width, height))


if __name__ == "__main__":
    main()
