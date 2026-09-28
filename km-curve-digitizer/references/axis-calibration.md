# Mark and review axis ticks before tracing curves

The axis-line intersection is a pixel location, not an assumed `(0, 0)` data value. Codex must read two clear printed tick labels on each axis and mark where their ticks meet the axis. Prefer well-separated ticks. Keep the plot bounds separate: they define where the curve is searched, while the four tick marks define how pixels become data values.

Create a marks file from the source image. Pixel positions are measured in the original, uncropped image supplied to the command:

```json
{
  "axis_bounds": {"left": 80, "right": 570, "top": 30, "bottom": 280},
  "x_ticks": [
    {"value": 0, "x_pixel": 120},
    {"value": 30, "x_pixel": 520}
  ],
  "y_ticks": [
    {"value": 20, "y_pixel": 250},
    {"value": 100, "y_pixel": 50}
  ],
  "x_check_ticks": [{"value": 15, "x_pixel": 320}],
  "y_check_ticks": [{"value": 60, "y_pixel": 150}]
}
```

`axis_bounds` may be omitted to start with automatically detected plot bounds, but check that blue rectangle in the review image. Tick values must agree with `semantic.json` (including the percentage convention). The tick points need not be at a corner or at the data minimum/maximum. For a truncated y-axis, mark actual visible values rather than manufacturing a zero tick.

When another clear tick is available, mark it in `x_check_ticks` or `y_check_ticks`. These extra ticks are not used to set the calibration. The tool predicts where each should be from the first two marks, reports the pixel difference, and draws a green box when it agrees within 3 pixels or a red box otherwise. A difference is a reason to inspect the source and correct a mark or reconsider whether the scale is linear; it is not an automatic edit.

```bash
python3 <skill-dir>/scripts/calibrate_axis.py figure.png \
  --semantic-json semantic.json \
  --marks-json axis-marks.json \
  --output-dir axis-review
```

View `axis-review/axis_review.png` and read `axis-review/axis_review.json`. Check every orange tick marker and its numeric label against the source, the independent check ticks, the blue plot rectangle, and the reported values implied at the line intersection. If a marker sits on a label rather than its tick, or if an axis break/nonlinear scale is present, stop and resolve that before extraction. The tool performs a linear calibration and cannot correctly represent logarithmic or broken axes.

When the marks are correct, use the generated override:

```bash
python3 <skill-dir>/scripts/extract_km.py figure.png \
  --semantic-json semantic.json \
  --axis-json axis-review/axis.json \
  --output-json output/result.json \
  --review-dir output/review
```

The override stores plot bounds and four reference positions independently. Keep the marks JSON and review image with the result so a later reviewer can see what Codex chose. Curve point edits should begin only after this calibration agrees with the original figure.

If an already accepted result has model-authored curve edits, recalibrate that result instead of discarding those edits with a fresh extraction:

```bash
python3 <skill-dir>/scripts/recalibrate_result.py accepted/result.json \
  --axis-json axis-review/axis.json \
  --observation "The printed zero tick is right of the plot frame" \
  --output-dir recalibrated-candidate
```

This preserves the accepted *displayed* pixel steps, moves their synthetic time-zero point to the newly marked zero tick, and records any detector points omitted at or before that tick. It recomputes data values and risk-cell locations and creates a candidate revision. Inspect its new overlay and every source-first scan window, then explicitly accept with `refine_km.py verify`. A new calibration invalidates the old scan-review signature. If the script refuses because a trace exceeds the 0–1 survival range by more than a small antialiasing offset, inspect and edit the offending region instead of clipping it silently.
