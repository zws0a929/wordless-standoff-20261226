#!/usr/bin/env python3
"""High Noon on the Rug — wordless standoff entry.

Writes the bundled scene.png (robot vacuum vs. one stubborn sock,
western high-noon standoff, no text) to entry.png in the output dir.
Standard library only.
"""
import os
import shutil
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024  # 1 MiB gate
MAX_DIM = 1024


def check_png(path):
    """Verify PNG signature, IHDR dimensions and the size gate."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 33 or head[:8] != PNG_SIGNATURE:
        raise ValueError(f"{path} is not a PNG")
    if head[12:16] != b"IHDR":
        raise ValueError(f"{path} has no IHDR chunk")
    width, height = struct.unpack(">II", head[16:24])
    size = os.path.getsize(path)
    if width > MAX_DIM or height > MAX_DIM:
        raise ValueError(f"image {width}x{height} exceeds {MAX_DIM}x{MAX_DIM}")
    if size > MAX_BYTES:
        raise ValueError(f"image {size} bytes exceeds 1 MiB")
    return width, height, size


def scene_path():
    """Bundled image lives next to this file, wherever the repo is."""
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "scene.png")


def main():
    src = scene_path()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    # Write via a temp file in the same directory, then rename, so a
    # reader never sees a half-written entry.png.
    tmp = dst + ".tmp"
    shutil.copyfile(src, tmp)
    os.chmod(tmp, 0o644)
    os.replace(tmp, dst)
    os.chmod(dst, 0o644)
    width, height, size = check_png(dst)
    print(f"wrote {dst} ({width}x{height}, {size} bytes, mode 0644)")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        sys.exit(1)
