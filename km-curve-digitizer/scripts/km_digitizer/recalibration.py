"""Reproject an accepted pixel trace after model-reviewed axis calibration."""

from __future__ import annotations

from datetime import datetime, timezone

import numpy as np
from PIL import Image

from .contracts import AxisAnchors, AxisBounds, CurveRevision, ExtractionResult
from .extractor.coord import pixel_to_data
from .extractor.risk_table import locate_risk_table_cells
from .extractor.validator import ExtractionValidator
from .review import _curve_data_to_pixel_trace


def recalibrate_result(
    parent: ExtractionResult,
    bounds: AxisBounds,
    anchors: AxisAnchors,
    *,
    observation: str,
) -> ExtractionResult:
    """Keep the accepted visible steps, changing only their data calibration.

    The displayed (post-cleaning) pixel trace, rather than raw detector pixels,
    is the accepted visual evidence. A synthetic time-zero point is moved to the
    newly marked zero tick. Points before that tick are omitted and audited.
    """
    if not observation.strip():
        raise ValueError("A source-based calibration observation is required")
    if parent.revisions and parent.revisions[-1].status != "accepted":
        raise ValueError("Recalibration requires an accepted parent result")
    edited = parent.model_copy(deep=True)
    edited.axis_bounds = bounds
    edited.axis_anchors = anchors
    actions: list[dict] = []
    for curve in edited.curves:
        previous = next(item for item in parent.curves if item.id == curve.id)
        old_x, old_y = _curve_data_to_pixel_trace(parent, previous)
        if abs(previous.time[0]) > 1e-9:
            raise ValueError(f"Curve {curve.name} has no time-zero origin")
        origin_id = previous.point_ids[0]
        keep = old_x[1:] > anchors.x_min_point.x + 1e-6
        omitted_ids = [point_id for point_id, selected in zip(previous.point_ids[1:], keep) if not selected]
        x = np.concatenate(([float(anchors.x_min_point.x)], old_x[1:][keep]))
        y = np.concatenate(([float(anchors.y_max_point.y)], old_y[1:][keep]))
        ids = [origin_id] + [point_id for point_id, selected in zip(previous.point_ids[1:], keep) if selected]
        if len(x) < 2 or np.any(np.diff(x) <= 0):
            raise ValueError(f"Curve {curve.name} cannot be projected onto the new x-axis")
        time, survival = pixel_to_data(
            x, y, bounds, edited.semantic.x_axis, edited.semantic.y_axis,
            axis_anchors=anchors,
        )
        # Printed 100% lines are often one or two pixels away from the ink's
        # antialiased edge. Preserve the accepted trace except for this small
        # above-100% difference; never conceal a materially displaced trace.
        above_one = survival > 1 + 1e-6
        above_pixel_distance = float(np.max(anchors.y_max_point.y - y[above_one])) if np.any(above_one) else 0.0
        if np.min(survival) < -1e-6 or above_pixel_distance > 3:
            raise ValueError(f"Curve {curve.name} leaves the 0–1 survival range; inspect source and edit explicitly")
        y[above_one] = float(anchors.y_max_point.y)
        survival[above_one] = 1.0
        if np.any(np.diff(survival) > 1e-6):
            raise ValueError(f"Curve {curve.name} rises after recalibration; inspect source and edit explicitly")
        curve.x_pixels = x.tolist()
        curve.y_pixels = y.tolist()
        curve.time = time.tolist()
        curve.survival = survival.tolist()
        curve.point_ids = ids
        curve.point_count = len(ids)
        actions.append({
            "type": "recalibrate_curve",
            "curve": curve.name,
            "preserved_visible_points": len(ids) - 1,
            "moved_origin_id": origin_id,
            "omitted_at_or_before_zero_point_ids": omitted_ids,
            "clipped_above_100_percent_point_ids": [point_id for point_id, clipped in zip(ids, above_one) if clipped],
        })
    image = np.asarray(Image.open(edited.image_path).convert("RGB"))
    edited.risk_cell_regions = locate_risk_table_cells(
        image, edited.semantic, bounds, anchors,
    )
    edited.validation = ExtractionValidator().validate(edited.semantic, edited.curves)
    actions.insert(0, {
        "type": "set_axis_calibration",
        "previous_bounds": parent.axis_bounds.model_dump(),
        "previous_anchors": parent.axis_anchors.model_dump(),
        "new_bounds": bounds.model_dump(),
        "new_anchors": anchors.model_dump(),
    })
    edited.revisions.append(CurveRevision(
        revision_id=f"r{len(edited.revisions) + 1:04d}",
        created_at=datetime.now(timezone.utc).isoformat(),
        observation=observation,
        reason="Reproject accepted visible pixel trace using model-marked labeled ticks",
        actions=actions,
        status="candidate",
    ))
    return ExtractionResult.model_validate(edited.model_dump())
