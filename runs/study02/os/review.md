# Review Bundle: axis_recalibration

## Summary

- Visual acceptance: `pending model review`
- Diagnostic checks: `6/8 passed` (navigation only)
- Diagnostic issues: `3`
- Image: `study02_os.png`
- Notes: Single OS panel extracted. Group names are labeled directly on the curves. X-axis unit inferred from 'Time, mo'. No total event counts are shown.

## Citation

Not provided

## Side-by-Side Review

| Original panel | Digitization overlay |
| --- | --- |
| ![original](original.png) | ![overlay](overlay.png) |



## Required Local Reviews

Acceptance requires comparing the source-only and overlay panes for every issue ID below.

- `q001-curve_identity_review`: [curve_identity_review](quality_hotspots/q001-curve_identity_review.png) — curves 'Tislelizumab plus chemotherapy' and 'Placebo plus chemotherapy' are within 4 pixels for 8 consecutive columns; inspect the source crop to confirm that neither trace changes identity
- `q002-curve_identity_review`: [curve_identity_review](quality_hotspots/q002-curve_identity_review.png) — curves 'Tislelizumab plus chemotherapy' and 'Placebo plus chemotherapy' are within 4 pixels for 13 consecutive columns; inspect the source crop to confirm that neither trace changes identity
- `q003-overlap_ambiguity`: [overlap_ambiguity](quality_hotspots/q003-overlap_ambiguity.png) — curves 'Tislelizumab plus chemotherapy' and 'Placebo plus chemotherapy' are within 4 pixels for 25 consecutive columns; inspect the source crop to confirm that neither trace changes identity



## Required Left-to-Right Scan

Inspect every overlapping window, source first, then each curve-focused overlay. Complete `scan_review.json`; acceptance is blocked by unreviewed, defective, or ambiguous windows.





## Number at Risk

![number-at-risk review](risk_table_review.png)


## Curves

- `Tislelizumab plus chemotherapy`: 618 points, tolerance=12
- `Placebo plus chemotherapy`: 627 points, tolerance=8

## Validation Issues

- `curve_identity_review`: curves 'Tislelizumab plus chemotherapy' and 'Placebo plus chemotherapy' are within 4 pixels for 8 consecutive columns; inspect the source crop to confirm that neither trace changes identity
- `curve_identity_review`: curves 'Tislelizumab plus chemotherapy' and 'Placebo plus chemotherapy' are within 4 pixels for 13 consecutive columns; inspect the source crop to confirm that neither trace changes identity
- `overlap_ambiguity`: curves 'Tislelizumab plus chemotherapy' and 'Placebo plus chemotherapy' are within 4 pixels for 25 consecutive columns; inspect the source crop to confirm that neither trace changes identity

## Files

- [digitized_curves.csv](digitized_curves.csv)
- [validation_issues.csv](validation_issues.csv)
- [quality_hotspots.json](quality_hotspots.json)
- [scan_windows.json](scan_windows/scan_windows.json)
- [scan_review.json](scan_windows/scan_review.json)
- [risk_table.csv](risk_table.csv)
- [risk_table.json](risk_table.json)
