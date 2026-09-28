# Review Bundle: axis_recalibration

## Summary

- Visual acceptance: `pending model review`
- Diagnostic checks: `8/8 passed` (navigation only)
- Diagnostic issues: `0`
- Image: `study02_pfs.png`
- Notes: Focused on the PFS panel only. Legend labels were read from in-plot text next to each curve. No confidence interval shading/bands are visible. Circular markers indicate censoring. X-axis label is not explicitly visible in the crop, but months are implied by the tick marks and standard KM formatting.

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

- `Tislelizumab plus chemotherapy`: 611 points, tolerance=8
- `Placebo plus chemotherapy`: 630 points, tolerance=8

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
