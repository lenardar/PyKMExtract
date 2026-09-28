# Review Bundle: axis_recalibration

## Summary

- Visual acceptance: `pending model review`
- Diagnostic checks: `8/8 passed` (navigation only)
- Diagnostic issues: `0`
- Image: `study03_os.png`
- Notes: Focused on panel B (Duration of response), which is the only panel with y-axis labeled 'Patients, %' and an at-risk table for Maintenance group vs BSC group. Legend names inferred from the at-risk labels because no separate legend is shown in this panel. Hazard ratio text present, but total events are not reported.

## Citation

Not provided

## Side-by-Side Review

| Original panel | Digitization overlay |
| --- | --- |
| ![original](original.png) | ![overlay](overlay.png) |



## Required Local Reviews

No automatically localized high-risk regions.



## Required Left-to-Right Scan

Inspect every overlapping window, source first, then each curve-focused overlay. Complete `scan_review.json`; acceptance is blocked by unreviewed, defective, or ambiguous windows.





## Number at Risk

![number-at-risk review](risk_table_review.png)


## Curves

- `Maintenance group`: 252 points, tolerance=24
- `BSC group`: 270 points, tolerance=52

## Validation Issues

- None

## Files

- [digitized_curves.csv](digitized_curves.csv)
- [validation_issues.csv](validation_issues.csv)
- [quality_hotspots.json](quality_hotspots.json)
- [scan_windows.json](scan_windows/scan_windows.json)
- [scan_review.json](scan_windows/scan_review.json)
- [risk_table.csv](risk_table.csv)
- [risk_table.json](risk_table.json)
