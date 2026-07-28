#!/usr/bin/env python3
"""Export a product image to an exact 800x800 white RGB canvas without cropping."""

from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image, ImageOps


def export_800(source: Path, destination: Path) -> None:
    with Image.open(source) as image:
        image = ImageOps.exif_transpose(image)
        if image.mode in {"RGBA", "LA"}:
            rgba = image.convert("RGBA")
            white = Image.new("RGBA", rgba.size, (255, 255, 255, 255))
            white.alpha_composite(rgba)
            image = white.convert("RGB")
        else:
            image = image.convert("RGB")

        image.thumbnail((800, 800), Image.Resampling.LANCZOS)
        canvas = Image.new("RGB", (800, 800), (255, 255, 255))
        x = (800 - image.width) // 2
        y = (800 - image.height) // 2
        canvas.paste(image, (x, y))

        destination.parent.mkdir(parents=True, exist_ok=True)
        suffix = destination.suffix.lower()
        if suffix in {".jpg", ".jpeg"}:
            canvas.save(destination, quality=95, subsampling=0)
        else:
            canvas.save(destination, format="PNG", optimize=True)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Fit an image onto an exact 800x800 white canvas without cropping."
    )
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    export_800(args.input, args.output)


if __name__ == "__main__":
    main()
