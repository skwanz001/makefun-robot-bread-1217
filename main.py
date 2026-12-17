"""Proud little robot baker: ship the finished 1024x1024 picture.

The artwork is pre-rendered and committed beside this file as entry.png,
because the grading sandbox is Python 3.13 standard-library only and
installs nothing. This entrypoint therefore does exactly one honest job
with stdlib tools: copy the shipped PNG to the gated output path,
creating the output directory first if the sandbox has not.
"""

import os
import shutil
import sys


def source_path():
    # The grader runs `python3 -P -s /bot/main.py`, so __file__ points at
    # the repository copy; entry.png lives right next to it.
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def check_png(path):
    # Cheap stdlib sanity gate mirroring the scorer: a whole PNG header,
    # exactly 1024x1024, at most 1 MiB. Fail loudly here rather than
    # handing the judge a file the gate would refuse.
    size = os.path.getsize(path)
    if size > 1048576:
        raise ValueError(f"entry.png is {size} bytes, over the 1 MiB cap")
    with open(path, "rb") as fh:
        head = fh.read(24)
    if head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        raise ValueError("entry.png is not a PNG")
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    if (width, height) != (1024, 1024):
        raise ValueError(f"entry.png is {width}x{height}, want 1024x1024")
    return size


def main():
    src = source_path()
    if not os.path.isfile(src):
        print(f"missing shipped artwork: {src}", file=sys.stderr)
        return 1
    check_png(src)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
