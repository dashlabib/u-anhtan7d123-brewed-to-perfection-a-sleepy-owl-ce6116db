#!/usr/bin/env python3
"""Copy the sleepy-owl entry.png to /output/entry.png and verify it."""

import os, shutil, struct, sys

def dimensions(data):
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        if len(data) < 24 or data[12:16] != b"IHDR":
            raise ValueError("invalid PNG IHDR")
        w, h = struct.unpack(">II", data[16:24])
        return w, h
    if data[:2] == b"\xff\xd8":
        i = 2
        while i + 9 < len(data):
            if data[i] != 0xFF:
                raise ValueError("invalid JPEG marker")
            marker = data[i + 1]
            if marker in (0xC0, 0xC1, 0xC2):
                h, w = struct.unpack(">HH", data[i + 5:i + 9])
                return w, h
            length = struct.unpack(">H", data[i + 2:i + 4])[0]
            i += 2 + length
        raise ValueError("JPEG SOF not found")
    raise ValueError("unsupported image signature (expected PNG or JPEG)")

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    with open(src, "rb") as f:
        data = f.read()
    if len(data) > 1024 * 1024:
        raise ValueError(f"entry.png too large: {len(data)} > {1024*1024}")
    w, h = dimensions(data)
    if (w, h) != (1024, 1024):
        raise ValueError(f"dimensions must be exactly 1024x1024, got {w}x{h}")
    try:
        os.makedirs("/output", exist_ok=True)
        dst = "/output/entry.png"
        shutil.copyfile(src, dst)
    except OSError:
        dst = os.path.join(os.getcwd(), "out-entry.png")
        shutil.copyfile(src, dst)
    print(f"OK {w}x{h} {len(data)} bytes -> {dst}")

if __name__ == "__main__":
    main()
