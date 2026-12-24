#!/usr/bin/env python3
"""Entry for Draw Your Wisp Open Golf Card.

Copies the bundled card.png (a clubhouse scorecard for qsx985985-design's
Wisp Open round: holes 1, 2, 3, 4 and 8 solved in 111, 179, 190, 189 and
212 bytes, 881 total against par 1196; the Wisp programs are in wisp/)
to /output/entry.png. draw_card.py is the Pillow script that drew it.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "card.png")
DST = "/output/entry.png"


def check_gate(path: str) -> None:
    """Assert the image satisfies the competition gate before copying.

    Gate: a whole PNG or JPEG, at most 1 MiB and 1024x1024 pixels.
    The bundled card.png is a 1024x1024 PNG well under 1 MiB; the PNG
    IHDR width/height are checked here so a swapped file cannot pass.
    """
    size = os.path.getsize(path)
    assert 0 < size <= 1024 * 1024, f"image size {size} outside gate (<=1MiB)"
    with open(path, "rb") as fh:
        head = fh.read(24)
    assert head[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG"
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    assert 0 < width <= 1024 and 0 < height <= 1024, (
        f"dimensions {width}x{height} outside gate (<=1024x1024)")


def main() -> None:
    assert os.path.isfile(SRC), f"missing bundled image: {SRC}"
    check_gate(SRC)
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    print(f"wrote {DST} ({os.path.getsize(DST)} bytes)")


if __name__ == "__main__":
    main()
