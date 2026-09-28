#!/usr/bin/env python3
"""Render Codex-marked axis ticks before extracting a KM curve."""

import argparse
import json
from pathlib import Path

from km_digitizer.axis_calibration import calibrate_axis


def main() -> int:
    parser = argparse.ArgumentParser(description="Review axis calibration from two labeled ticks per axis")
    parser.add_argument("image")
    parser.add_argument("--semantic-json", required=True)
    parser.add_argument("--marks-json", required=True)
    parser.add_argument("--output-dir", required=True)
    args = parser.parse_args()
    try:
        report = calibrate_axis(
            args.image,
            json.loads(Path(args.semantic_json).read_text(encoding="utf-8")),
            json.loads(Path(args.marks_json).read_text(encoding="utf-8")),
            args.output_dir,
        )
    except (ValueError, KeyError, TypeError) as exc:
        parser.error(str(exc))
    print(json.dumps(report["axis_intersection_estimate"], ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
