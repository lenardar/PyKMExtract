"""Model-marked ticks must not inherit the axis-line intersection as zero."""

from __future__ import annotations

import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from PIL import Image, ImageDraw

from km_digitizer.axis_calibration import calibrate_axis
from km_digitizer.extractor.coord import pixel_to_data
from km_digitizer.contracts import AxisAnchors, AxisBounds, XAxisSpec, YAxisSpec
from km_digitizer.contracts import ExtractionResult
from km_digitizer.recalibration import recalibrate_result
from km_digitizer.review import _curve_data_to_pixel_trace, result_review_signature
import numpy as np


class AxisCalibrationTests(unittest.TestCase):
    def test_recalibration_preserves_accepted_point_edits_and_changes_signature(self):
        root = Path(__file__).resolve().parents[1]
        accepted = ExtractionResult.model_validate_json(
            (root / "runs/study01/pfs/result.json").read_text(encoding="utf-8")
        )
        axis = json.loads(
            (root / "runs/study01/pfs/axis.json").read_text(encoding="utf-8")
        )
        axis["axis_anchors"]["y_min_point"]["y"] += 1
        reprojected = recalibrate_result(
            accepted,
            AxisBounds.model_validate(axis["axis_bounds"]),
            AxisAnchors.model_validate(axis["axis_anchors"]),
            observation="Visible 0% label aligns with y=277",
        )
        self.assertEqual(len(reprojected.revisions), len(accepted.revisions) + 1)
        self.assertEqual(reprojected.revisions[-1].status, "candidate")
        self.assertNotEqual(result_review_signature(reprojected), result_review_signature(accepted))
        self.assertEqual(reprojected.semantic.at_risk_table, accepted.semantic.at_risk_table)
        for old, new in zip(accepted.curves, reprojected.curves):
            self.assertEqual(old.point_ids, new.point_ids)
            old_display_x, old_display_y = _curve_data_to_pixel_trace(accepted, old)
            new_display_x, new_display_y = _curve_data_to_pixel_trace(reprojected, new)
            np.testing.assert_allclose(new_display_x[1:], old_display_x[1:])
            np.testing.assert_allclose(new_display_y[1:], old_display_y[1:])
            self.assertEqual(new.time[0], 0)
            self.assertEqual(new.survival[0], 1)
        self.assertEqual(accepted.axis_anchors.y_min_point.y, 277)

    def test_recalibration_moves_origin_and_omits_pre_zero_detector_points(self):
        root = Path(__file__).resolve().parents[1]
        accepted = ExtractionResult.model_validate_json(
            (root / "runs/study02/pfs/result.json").read_text(encoding="utf-8")
        )
        axis = json.loads(
            (root / "runs/study02/pfs/axis.json").read_text(encoding="utf-8")
        )
        # Recreate an older frame-based calibration with six detector pixels
        # before the printed zero tick, without retaining a separate trial tree.
        parent = accepted.model_copy(deep=True)
        parent.axis_anchors.x_min_point.x = 148
        for curve in parent.curves:
            curve.x_pixels[0] = 148.0
            if curve.id == 2:
                curve.x_pixels[1:1] = [float(x) for x in range(156, 162)]
                curve.y_pixels[1:1] = [7.0] * 6
                curve.point_ids[1:1] = [f"synthetic-prezero-{x}" for x in range(156, 162)]
            time, survival = pixel_to_data(
                np.asarray(curve.x_pixels), np.asarray(curve.y_pixels),
                parent.axis_bounds, parent.semantic.x_axis, parent.semantic.y_axis,
                axis_anchors=parent.axis_anchors,
            )
            curve.time = time.tolist()
            curve.survival = survival.tolist()
            curve.point_count = len(curve.time)
        reprojected = recalibrate_result(
            parent,
            AxisBounds.model_validate(axis["axis_bounds"]),
            AxisAnchors.model_validate(axis["axis_anchors"]),
            observation="Printed zero-month tick aligns with x=162",
        )
        self.assertEqual(reprojected.curves[0].x_pixels[0], 162)
        self.assertEqual(reprojected.curves[1].x_pixels[0], 162)
        self.assertTrue(all(x > 162 for curve in reprojected.curves for x in curve.x_pixels[1:]))
        actions = reprojected.revisions[-1].actions
        self.assertEqual(len(actions[2]["omitted_at_or_before_zero_point_ids"]), 6)
        self.assertEqual(parent.curves[1].x_pixels[0], 148)

    def test_real_pfs_zero_gridline_is_above_axis_line(self):
        root = Path(__file__).resolve().parents[1]
        image_path = root / "images" / "study01_pfs.png"
        accepted = json.loads(
            (root / "runs/study01/pfs/result.json").read_text(encoding="utf-8")
        )
        marks = {
            "axis_bounds": accepted["axis_bounds"],
            "x_ticks": [{"value": 0, "x_pixel": 120}, {"value": 54, "x_pixel": 797}],
            "y_ticks": [{"value": 0, "y_pixel": 277}, {"value": 100, "y_pixel": 43}],
            "x_check_ticks": [{"value": 24, "x_pixel": 421}],
            "y_check_ticks": [{"value": 60, "y_pixel": 137}],
        }
        with TemporaryDirectory() as temp:
            report = calibrate_axis(str(image_path), accepted["semantic"], marks, temp)
            payload = json.loads((Path(temp) / "axis.json").read_text(encoding="utf-8"))
            self.assertEqual(payload["axis_anchors"]["y_min_point"]["y"], 277)
            self.assertEqual(payload["axis_bounds"]["bottom"], 291)
            self.assertFalse(report["intersection_is_zero"])
            self.assertLess(report["axis_intersection_estimate"]["y_value"], 0)
            self.assertTrue(report["independent_tick_checks"]["x"][0]["agrees_with_calibration"])
            self.assertTrue(report["independent_tick_checks"]["y"][0]["agrees_with_calibration"])

    def test_two_labeled_ticks_calibrate_independently_of_intersection(self):
        with TemporaryDirectory() as temp:
            image_path = Path(temp) / "figure.png"
            image = Image.new("RGB", (600, 360), "white")
            draw = ImageDraw.Draw(image)
            draw.line((80, 30, 80, 280), fill="black", width=2)
            draw.line((80, 280, 570, 280), fill="black", width=2)
            image.save(image_path)
            semantic = {
                "n_curves": 1,
                "x_axis": {"min": 0, "max": 30, "unit": "months"},
                "y_axis": {"min": 0, "max": 100, "is_percentage": True},
                "curves": [{"id": 1, "legend_name": "Treatment", "rgb_approx": [0, 0, 255]}],
            }
            marks = {
                "axis_bounds": {"left": 80, "right": 570, "top": 30, "bottom": 280},
                "x_ticks": [{"value": 0, "x_pixel": 120}, {"value": 30, "x_pixel": 520}],
                "y_ticks": [{"value": 20, "y_pixel": 250}, {"value": 100, "y_pixel": 50}],
                "x_check_ticks": [{"value": 15, "x_pixel": 325}],
                "y_check_ticks": [{"value": 60, "y_pixel": 150}],
            }
            output = Path(temp) / "calibration"
            report = calibrate_axis(str(image_path), semantic, marks, str(output))
            self.assertFalse(report["intersection_is_zero"])
            self.assertAlmostEqual(report["axis_intersection_estimate"]["x_value"], -3)
            self.assertAlmostEqual(report["axis_intersection_estimate"]["y_value"], 8)
            self.assertFalse(report["independent_tick_checks"]["x"][0]["agrees_with_calibration"])
            self.assertTrue(report["independent_tick_checks"]["y"][0]["agrees_with_calibration"])
            payload = json.loads((output / "axis.json").read_text(encoding="utf-8"))
            anchors = AxisAnchors.model_validate(payload["axis_anchors"])
            self.assertEqual(anchors.x_min_point.x, 120)
            self.assertEqual(anchors.y_min_point.y, 300)
            x_data, y_data = pixel_to_data(
                np.array([120, 320, 520]),
                np.array([50, 150, 250]),
                AxisBounds.model_validate(payload["axis_bounds"]),
                XAxisSpec.model_validate(semantic["x_axis"]),
                YAxisSpec.model_validate(semantic["y_axis"]),
                axis_anchors=anchors,
            )
            np.testing.assert_allclose(x_data, [0, 15, 30])
            np.testing.assert_allclose(y_data, [1, 0.6, 0.2])
            self.assertTrue((output / "axis_review.png").exists())


if __name__ == "__main__":
    unittest.main()
