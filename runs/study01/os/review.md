# Review Bundle: axis_recalibration

## Summary

- Visual acceptance: `pending model review`
- Diagnostic checks: `6/8 passed` (navigation only)
- Diagnostic issues: `7`
- Image: `study01_os.png`
- Notes: Focused on panel A (Overall survival) only. Legend shared within figure indicates orange=Tislelizumab and blue=Sorafenib. No total event counts shown for OS panel. Censoring marks are visible as tick marks on curves.

## Citation

Not provided

## Side-by-Side Review

| Original panel | Digitization overlay |
| --- | --- |
| ![original](original.png) | ![overlay](overlay.png) |



## Required Local Reviews

Acceptance requires comparing the source-only and overlay panes for every issue ID below.

- `q001-overlap_ambiguity`: [overlap_ambiguity](quality_hotspots/q001-overlap_ambiguity.png) — curves 'Tislelizumab' and 'Sorafenib' are within 4 pixels for 23 consecutive columns; inspect the source crop to confirm that neither trace changes identity
- `q002-curve_identity_review`: [curve_identity_review](quality_hotspots/q002-curve_identity_review.png) — curves 'Tislelizumab' and 'Sorafenib' are within 4 pixels for 7 consecutive columns; inspect the source crop to confirm that neither trace changes identity
- `q003-overlap_ambiguity`: [overlap_ambiguity](quality_hotspots/q003-overlap_ambiguity.png) — curves 'Tislelizumab' and 'Sorafenib' are within 4 pixels for 22 consecutive columns; inspect the source crop to confirm that neither trace changes identity
- `q004-curve_identity_review`: [curve_identity_review](quality_hotspots/q004-curve_identity_review.png) — curves 'Tislelizumab' and 'Sorafenib' are within 4 pixels for 13 consecutive columns; inspect the source crop to confirm that neither trace changes identity
- `q005-curve_identity_review`: [curve_identity_review](quality_hotspots/q005-curve_identity_review.png) — curves 'Tislelizumab' and 'Sorafenib' are within 4 pixels for 18 consecutive columns; inspect the source crop to confirm that neither trace changes identity
- `q006-overlap_ambiguity`: [overlap_ambiguity](quality_hotspots/q006-overlap_ambiguity.png) — curves 'Tislelizumab' and 'Sorafenib' are within 4 pixels for 20 consecutive columns; inspect the source crop to confirm that neither trace changes identity
- `q007-overlap_ambiguity`: [overlap_ambiguity](quality_hotspots/q007-overlap_ambiguity.png) — curves 'Tislelizumab' and 'Sorafenib' are within 4 pixels for 32 consecutive columns; inspect the source crop to confirm that neither trace changes identity



## Required Left-to-Right Scan

Inspect every overlapping window, source first, then each curve-focused overlay. Complete `scan_review.json`; acceptance is blocked by unreviewed, defective, or ambiguous windows.





## Number at Risk

![number-at-risk review](risk_table_review.png)


## Curves

- `Tislelizumab`: 642 points, tolerance=32
- `Sorafenib`: 657 points, tolerance=52

## Validation Issues

- `overlap_ambiguity`: curves 'Tislelizumab' and 'Sorafenib' are within 4 pixels for 23 consecutive columns; inspect the source crop to confirm that neither trace changes identity
- `curve_identity_review`: curves 'Tislelizumab' and 'Sorafenib' are within 4 pixels for 7 consecutive columns; inspect the source crop to confirm that neither trace changes identity
- `overlap_ambiguity`: curves 'Tislelizumab' and 'Sorafenib' are within 4 pixels for 22 consecutive columns; inspect the source crop to confirm that neither trace changes identity
- `curve_identity_review`: curves 'Tislelizumab' and 'Sorafenib' are within 4 pixels for 13 consecutive columns; inspect the source crop to confirm that neither trace changes identity
- `curve_identity_review`: curves 'Tislelizumab' and 'Sorafenib' are within 4 pixels for 18 consecutive columns; inspect the source crop to confirm that neither trace changes identity
- `overlap_ambiguity`: curves 'Tislelizumab' and 'Sorafenib' are within 4 pixels for 20 consecutive columns; inspect the source crop to confirm that neither trace changes identity
- `overlap_ambiguity`: curves 'Tislelizumab' and 'Sorafenib' are within 4 pixels for 32 consecutive columns; inspect the source crop to confirm that neither trace changes identity

## Files

- [digitized_curves.csv](digitized_curves.csv)
- [validation_issues.csv](validation_issues.csv)
- [quality_hotspots.json](quality_hotspots.json)
- [scan_windows.json](scan_windows/scan_windows.json)
- [scan_review.json](scan_windows/scan_review.json)
- [risk_table.csv](risk_table.csv)
- [risk_table.json](risk_table.json)
