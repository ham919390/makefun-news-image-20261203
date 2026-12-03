import os
import shutil
import struct
import sys

MAX_BYTES = 1048576
MAX_DIM = 1024


def read_png_size(path):
    with open(path, "rb") as f:
        head = f.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG")
    if head[12:16] != b"IHDR":
        raise SystemExit("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    size = os.path.getsize(src)
    if size > MAX_BYTES:
        raise SystemExit("entry.png is %d bytes, over the 1 MiB cap" % size)
    width, height = read_png_size(src)
    if width < 1 or height < 1 or width > MAX_DIM or height > MAX_DIM:
        raise SystemExit("entry.png is %dx%d, outside the 1x1-1024x1024 gate"
                         % (width, height))
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))
    print("copied entry.png (%dx%d, %d bytes)" % (width, height, size))


if __name__ == "__main__":
    main()
