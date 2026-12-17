"""A tiny flour-dusted robot proudly holding a lopsided sourdough loaf.

The picture itself ships in this repository as ``entry.jpg`` (a square
1024x1024 JPEG). This program copies those exact bytes to
``/output/entry.png`` -- the gate accepts a whole PNG or JPEG at that
path -- so every run produces byte-identical output. Standard library
only, no network, nothing read from outside the repository.
"""

import os
import sys

MAX_BYTES = 1024 * 1024  # the gate's 1 MiB cap
ASSET_NAME = "entry.jpg"


def asset_path():
    """The shipped picture, beside this file wherever the repo is run."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, ASSET_NAME)


def jpeg_size(data):
    """(width, height) from the JPEG start-of-frame segment."""
    pos = 2
    while pos + 9 < len(data):
        if data[pos] != 0xFF:
            break
        marker = data[pos + 1]
        length = int.from_bytes(data[pos + 2:pos + 4], "big")
        if marker in (0xC0, 0xC1, 0xC2):  # SOF0 / SOF1 / SOF2
            height = int.from_bytes(data[pos + 5:pos + 7], "big")
            width = int.from_bytes(data[pos + 7:pos + 9], "big")
            return width, height
        pos += 2 + length
    raise SystemExit("entry.jpg has no JPEG frame header")


def load_picture():
    """Read the shipped JPEG and sanity-check it before writing."""
    with open(asset_path(), "rb") as handle:
        data = handle.read()
    if len(data) > MAX_BYTES:
        raise SystemExit("entry.jpg is over the 1 MiB gate cap")
    if not (data.startswith(b"\xff\xd8") and data.endswith(b"\xff\xd9")):
        raise SystemExit("entry.jpg is not a whole JPEG")
    if jpeg_size(data) != (1024, 1024):
        raise SystemExit("entry.jpg is not 1024x1024")
    return data


def write_picture(path, data):
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.png"
    write_picture(path, load_picture())


if __name__ == "__main__":
    main()
