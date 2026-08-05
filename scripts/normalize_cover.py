#!/usr/bin/env python3
"""Center-crop an image to 16:9 and save an exact 1920x1080 PNG."""

from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image, ImageOps


TARGET_SIZE = (1920, 1080)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Center-crop an image to 16:9 and save a 1920x1080 PNG."
    )
    parser.add_argument("input", type=Path, help="Source image path")
    parser.add_argument("output", type=Path, help="Destination .png path")
    parser.add_argument(
        "--force",
        action="store_true",
        help="Allow replacing an existing destination file",
    )
    return parser.parse_args()


def normalize_cover(source: Path, destination: Path, force: bool = False) -> None:
    if not source.is_file():
        raise SystemExit(f"Input image does not exist: {source}")
    if destination.suffix.lower() != ".png":
        raise SystemExit("Output path must end with .png")
    if destination.exists() and not force:
        raise SystemExit(
            f"Output already exists: {destination}. Choose a versioned filename or use --force."
        )

    destination.parent.mkdir(parents=True, exist_ok=True)

    with Image.open(source) as opened:
        image = ImageOps.exif_transpose(opened)
        if image.mode not in ("RGB", "RGBA"):
            image = image.convert("RGBA" if "A" in image.getbands() else "RGB")

        fitted = ImageOps.fit(
            image,
            TARGET_SIZE,
            method=Image.Resampling.LANCZOS,
            centering=(0.5, 0.5),
        )
        fitted.save(destination, format="PNG", optimize=True)

    with Image.open(destination) as result:
        if result.format != "PNG" or result.size != TARGET_SIZE:
            raise SystemExit(
                f"Validation failed: expected PNG {TARGET_SIZE}, got {result.format} {result.size}"
            )


def main() -> None:
    args = parse_args()
    normalize_cover(args.input, args.output, args.force)
    print(f"Saved 1920x1080 PNG: {args.output}")


if __name__ == "__main__":
    main()
