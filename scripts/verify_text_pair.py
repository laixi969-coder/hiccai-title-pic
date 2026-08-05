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
    if x + width > TARGET_SIZE[0] or y + height > TARGET_SIZE[1]:
        raise argparse.ArgumentTypeError("box must stay inside the 1920x1080 canvas")
    return x, y, x + width, y + height


def load_png(path: Path) -> Image.Image:
    with Image.open(path) as image:
        if image.format != "PNG":
            raise ValueError(f"{path} is not a PNG")
        if image.size != TARGET_SIZE:
            raise ValueError(f"{path} is {image.size[0]}x{image.size[1]}, expected 1920x1080")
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
    args = parser.parse_args()

    try:
        text_image = load_png(args.text)
        no_text_image = load_png(args.no_text)
    except (FileNotFoundError, OSError, ValueError) as error:
        print(f"Pair validation failed: {error}", file=sys.stderr)
        return 1

    difference = ImageChops.difference(
        text_image.convert("RGB"), no_text_image.convert("RGB")
    )
    allowed_mask = Image.new("L", TARGET_SIZE, 0)
    mask_draw = ImageDraw.Draw(allowed_mask)
    for box in args.allow_box:
        mask_draw.rectangle(box, fill=255)

    outside_mask = ImageChops.invert(allowed_mask)
    outside_difference = Image.new("RGB", TARGET_SIZE, (0, 0, 0))
    outside_difference.paste(difference, mask=outside_mask)

    if outside_difference.getbbox() is not None:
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
