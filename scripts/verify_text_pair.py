#!/usr/bin/env python3
"""Verify that paired cover images differ only inside declared text rectangles."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw


TARGET_SIZE = (1920, 1080)


def parse_box(value: str) -> tuple[int, int, int, int]:
    try:
        x, y, width, height = (int(part.strip()) for part in value.split(","))
    except (TypeError, ValueError):
        raise argparse.ArgumentTypeError(
            "box must be x,y,width,height with integer values"
        ) from None
    if x < 0 or y < 0 or width <= 0 or height <= 0:
        raise argparse.ArgumentTypeError("box values must use non-negative x/y and positive size")
    return x, y, x + width, y + height


def load_png(path: Path, size: tuple[int, int] = TARGET_SIZE) -> Image.Image:
    with Image.open(path) as image:
        if image.format != "PNG":
            raise ValueError(f"{path} is not a PNG")
        if image.size != size:
            raise ValueError(f"{path} is {image.size[0]}x{image.size[1]}, expected {size[0]}x{size[1]}")
        return image.convert("RGBA")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--text", required=True, type=Path, help="cover with added typography")
    parser.add_argument("--no-text", required=True, type=Path, help="matching cover master")
    parser.add_argument(
        "--allow-box",
        action="append",
        required=True,
        type=parse_box,
        help="allowed text rectangle as x,y,width,height; repeat as needed",
    )
    parser.add_argument(
        "--size", nargs=2, type=int, metavar=("WIDTH", "HEIGHT"),
        default=TARGET_SIZE, help="Expected size in pixels (default: 1920 1080)",
    )
    args = parser.parse_args()
    width, height = args.size
    if min(width, height) <= 0:
        parser.error("width and height must be positive")
    for _, _, right, bottom in args.allow_box:
        if right > width or bottom > height:
            parser.error(f"text rectangles must stay inside the {width}x{height} canvas")

    try:
        text_image = load_png(args.text, (width, height))
        no_text_image = load_png(args.no_text, (width, height))
    except (FileNotFoundError, OSError, ValueError) as error:
        print(f"Pair validation failed: {error}", file=sys.stderr)
        return 1

    difference = ImageChops.difference(text_image, no_text_image)
    draw = ImageDraw.Draw(difference)
    for left, top, right, bottom in args.allow_box:
        # Pillow includes the last pixel. CLI rectangles use width and height.
        draw.rectangle((left, top, right - 1, bottom - 1), fill=(0, 0, 0, 0))

    if any(high for _, high in difference.getextrema()):
        print(
            "Pair validation failed: pixels differ outside the declared text rectangles.",
            file=sys.stderr,
        )
        return 1

    print(
        f"Pair is pixel-identical outside {len(args.allow_box)} declared text rectangle(s)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
