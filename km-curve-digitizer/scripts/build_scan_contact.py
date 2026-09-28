#!/usr/bin/env python3
"""Arrange required source and focused scan windows for left-to-right review."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scan_windows_json")
    parser.add_argument("--output-dir", required=True)
    args = parser.parse_args()
    manifest_path = Path(args.scan_windows_json)
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    output = Path(args.output_dir)
    output.mkdir(parents=True, exist_ok=True)
    kinds = [("source", None), ("all_curves", None)] + [
        (f"curve_{curve['id']}", str(curve["id"])) for curve in manifest["curves"]
    ]
    for kind, curve_id in kinds:
        key = "source_image" if kind == "source" else "all_curves_image" if kind == "all_curves" else None
        names = [
            window[key] if key else window["curve_images"][curve_id]
            for window in manifest["windows"]
        ]
        images = [Image.open(manifest_path.parent / name).convert("RGB") for name in names]
        gap, label_height = 8, 24
        width = sum(image.width for image in images) + gap * (len(images) - 1)
        height = max(image.height for image in images) + label_height
        board = Image.new("RGB", (width, height), "white")
        draw = ImageDraw.Draw(board)
        font = ImageFont.load_default()
        left = 0
        for window, image in zip(manifest["windows"], images):
            draw.text((left + 4, 4), window["window_id"], fill="black", font=font)
            board.paste(image, (left, label_height))
            left += image.width + gap
        board.save(output / f"contact_{kind}.png")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
