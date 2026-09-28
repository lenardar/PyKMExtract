#!/usr/bin/env python3
"""Recalibrate an accepted KM result without discarding accepted point edits."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import shutil

from km_digitizer.contracts import AxisAnchors, AxisBounds, ExtractionResult
from km_digitizer.recalibration import recalibrate_result
from km_digitizer.runtime import save_result_json


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("result", help="Previously accepted result JSON")
    parser.add_argument("--axis-json", required=True, help="Reviewed calibration axis.json")
    parser.add_argument("--observation", required=True, help="What the labeled source ticks show")
    parser.add_argument("--output-dir", required=True)
    args = parser.parse_args()
    output = Path(args.output_dir)
    if output.exists() and any(output.iterdir()):
        parser.error(f"Output directory is not empty: {output}")
    parent_path = Path(args.result)
    parent = ExtractionResult.model_validate_json(parent_path.read_text(encoding="utf-8"))
    axis = json.loads(Path(args.axis_json).read_text(encoding="utf-8"))
    edited = recalibrate_result(
        parent,
        AxisBounds.model_validate(axis["axis_bounds"]),
        AxisAnchors.model_validate(axis["axis_anchors"]),
        observation=args.observation,
    )
    output.mkdir(parents=True, exist_ok=True)
    shutil.copy2(parent_path, output / "parent_result.json")
    shutil.copy2(args.axis_json, output / "axis.json")
    parent.save_overlay(str(output / "before_overlay.png"))
    save_result_json(edited, str(output / "result.json"))
    bundle = edited.save_review_bundle(str(output / "review"), title="axis_recalibration")
    print(json.dumps({"result": str(output / "result.json"), "review": bundle,
                      "revision": edited.revisions[-1].model_dump(mode="json")},
                     indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
