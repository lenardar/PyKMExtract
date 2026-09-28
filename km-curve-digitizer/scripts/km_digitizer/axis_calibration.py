"""Reviewable axis calibration from model-marked, labeled ticks."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw, ImageFont

from .contracts import AxisAnchors, AxisBounds, SemanticExtraction
from .extractor.coord import detect_axis_bounds


def calibrate_axis(
    image_path: str,
    semantic_payload: dict[str, Any],
    marks: dict[str, Any],
    output_dir: str,
) -> dict[str, Any]:
    """Turn marked ticks into an override and a visual review board."""
    semantic = SemanticExtraction.model_validate(semantic_payload)
    image = Image.open(image_path).convert("RGB")
    width, height = image.size
    bounds = AxisBounds.model_validate(marks["axis_bounds"]) if "axis_bounds" in marks else detect_axis_bounds(image_path)
    if not (0 <= bounds.left < bounds.right < width and 0 <= bounds.top < bounds.bottom < height):
        raise ValueError("axis_bounds must lie inside the source image")

    x_ticks = _read_ticks(marks.get("x_ticks"), "x_pixel", width, "x")
    y_ticks = _read_ticks(marks.get("y_ticks"), "y_pixel", height, "y")
    (xv0, xp0), (xv1, xp1) = x_ticks
    (yv0, yp0), (yv1, yp1) = y_ticks
    if not (xv0 < xv1 and xp0 < xp1):
        raise ValueError("x ticks must increase in both value and pixel position")
    if not (yv0 < yv1 and yp0 > yp1):
        raise ValueError("y ticks must increase in value as pixel position moves upward")

    x_checks = _read_check_ticks(marks.get("x_check_ticks", []), "x_pixel", width, "x")
    y_checks = _read_check_ticks(marks.get("y_check_ticks", []), "y_pixel", height, "y")

    def x_at(value: float) -> int:
        return round(xp0 + (value - xv0) * (xp1 - xp0) / (xv1 - xv0))

    def y_at(value: float) -> int:
        return round(yp0 + (value - yv0) * (yp1 - yp0) / (yv1 - yv0))

    anchors = AxisAnchors.model_validate(
        {
            "x_min_point": {"x": x_at(semantic.x_axis.min), "y": bounds.bottom},
            "x_max_point": {"x": x_at(semantic.x_axis.max), "y": bounds.bottom},
            "y_min_point": {"x": bounds.left, "y": y_at(semantic.y_axis.min)},
            "y_max_point": {"x": bounds.left, "y": y_at(semantic.y_axis.max)},
        }
    )

    x_at_intersection = xv0 + (bounds.left - xp0) * (xv1 - xv0) / (xp1 - xp0)
    y_at_intersection = yv0 + (yp0 - bounds.bottom) * (yv1 - yv0) / (yp0 - yp1)
    check_tolerance = 3
    check_results = {
        "x": [
            _check_tick(value, pixel, x_at(value), check_tolerance)
            for value, pixel in x_checks
        ],
        "y": [
            _check_tick(value, pixel, y_at(value), check_tolerance)
            for value, pixel in y_checks
        ],
    }
    report = {
        "x_ticks": marks["x_ticks"],
        "y_ticks": marks["y_ticks"],
        "axis_intersection_estimate": {"x_value": x_at_intersection, "y_value": y_at_intersection},
        "intersection_is_zero": abs(x_at_intersection) < 1e-6 and abs(y_at_intersection) < 1e-6,
        "check_tolerance_pixels": check_tolerance,
        "independent_tick_checks": check_results,
        "review_note": "Check the marked ticks, labels, plot bounds, and inferred values at the line intersection against the source. The intersection is not assumed to be (0, 0).",
    }
    output = Path(output_dir)
    output.mkdir(parents=True, exist_ok=True)
    (output / "axis.json").write_text(
        json.dumps({"axis_bounds": bounds.model_dump(), "axis_anchors": anchors.model_dump()}, indent=2),
        encoding="utf-8",
    )
    (output / "axis_review.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    _save_review(image, bounds, x_ticks, y_ticks, report, output / "axis_review.png")
    return report


def _read_ticks(raw: Any, pixel_key: str, dimension: int, axis: str) -> list[tuple[float, int]]:
    if not isinstance(raw, list) or len(raw) != 2:
        raise ValueError(f"{axis}_ticks must contain exactly two visible labeled ticks")
    ticks: list[tuple[float, int]] = []
    for tick in raw:
        if not isinstance(tick, dict) or "value" not in tick or pixel_key not in tick:
            raise ValueError(f"each {axis} tick needs value and {pixel_key}")
        value = float(tick["value"])
        pixel = int(tick[pixel_key])
        if not (0 <= pixel < dimension):
            raise ValueError(f"{axis} tick pixel is outside the image")
        ticks.append((value, pixel))
    return ticks


def _read_check_ticks(raw: Any, pixel_key: str, dimension: int, axis: str) -> list[tuple[float, int]]:
    if not isinstance(raw, list):
        raise ValueError(f"{axis}_check_ticks must be a list")
    ticks: list[tuple[float, int]] = []
    for tick in raw:
        if not isinstance(tick, dict) or "value" not in tick or pixel_key not in tick:
            raise ValueError(f"each {axis} check tick needs value and {pixel_key}")
        value = float(tick["value"])
        pixel = int(tick[pixel_key])
        if not (0 <= pixel < dimension):
            raise ValueError(f"{axis} check tick pixel is outside the image")
        ticks.append((value, pixel))
    return ticks


def _check_tick(value: float, observed: int, expected: int, tolerance: int) -> dict[str, Any]:
    error = observed - expected
    return {
        "value": value,
        "observed_pixel": observed,
        "expected_pixel": expected,
        "error_pixels": error,
        "agrees_with_calibration": abs(error) <= tolerance,
    }


def _save_review(
    image: Image.Image,
    bounds: AxisBounds,
    x_ticks: list[tuple[float, int]],
    y_ticks: list[tuple[float, int]],
    report: dict[str, Any],
    path: Path,
) -> None:
    scale = 2
    board = image.resize((image.width * scale, image.height * scale))
    draw = ImageDraw.Draw(board)
    font = ImageFont.load_default()
    for font_path in ("DejaVuSans.ttf", "/System/Library/Fonts/Supplemental/Arial.ttf"):
        try:
            font = ImageFont.truetype(font_path, 24)
            break
        except OSError:
            continue
    box = tuple(scale * v for v in (bounds.left, bounds.top, bounds.right, bounds.bottom))
    draw.rectangle(box, outline="#215bd1", width=3)
    for value, pixel in x_ticks:
        x, y = pixel * scale, bounds.bottom * scale
        draw.ellipse((x - 7, y - 7, x + 7, y + 7), fill="#ea4f25", outline="white", width=2)
        label = f"x={value:g}"
        label_width = draw.textbbox((0, 0), label, font=font)[2]
        draw.text((min(x + 10, board.width - label_width - 8), y + 10), label, fill="#9b250b", stroke_width=2, stroke_fill="white", font=font)
    for value, pixel in y_ticks:
        x, y = bounds.left * scale, pixel * scale
        draw.ellipse((x - 7, y - 7, x + 7, y + 7), fill="#ea4f25", outline="white", width=2)
        draw.text((x + 10, max(0, y - 30)), f"y={value:g}", fill="#9b250b", stroke_width=2, stroke_fill="white", font=font)
    for axis, checks in report["independent_tick_checks"].items():
        for check in checks:
            x = check["observed_pixel"] * scale if axis == "x" else bounds.left * scale
            y = bounds.bottom * scale if axis == "x" else check["observed_pixel"] * scale
            color = "#159447" if check["agrees_with_calibration"] else "#c01824"
            draw.rectangle((x - 7, y - 7, x + 7, y + 7), outline=color, width=3)
    crossing = report["axis_intersection_estimate"]
    caption = f"Axis-line intersection implies x={crossing['x_value']:.3g}, y={crossing['y_value']:.3g}; do not assume zero"
    footer = Image.new("RGB", (board.width, 54), "white")
    ImageDraw.Draw(footer).text((8, 10), caption, fill="black", font=font)
    completed = Image.new("RGB", (board.width, board.height + footer.height), "white")
    completed.paste(board, (0, 0))
    completed.paste(footer, (0, board.height))
    completed.save(path)
