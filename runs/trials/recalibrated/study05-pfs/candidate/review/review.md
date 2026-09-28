# Review Bundle: axis_recalibration

## Summary

- Visual acceptance: `pending model review`
- Diagnostic checks: `7/8 passed` (navigation only)
- Diagnostic issues: `1`
- Image: `study05_pfs.png`
- Notes: Focused on panel A (PFS). Legend mapping taken from the figure legend. At-risk table values extracted from the PFS panel; parenthetical censored counts were present but not included in counts_by_curve. Hazard ratio shown for PFS is 0.65 (95% CI 0.46-0.91), p=0.013.

## Citation

Not provided

## Side-by-Side Review

| Original panel | Digitization overlay |
| --- | --- |
| ![original](original.png) | ![overlay](overlay.png) |



## Required Local Reviews

Acceptance requires comparing the source-only and overlay panes for every issue ID below.

- `q001-curve_identity_review`: [curve_identity_review](quality_hotspots/q001-curve_identity_review.png) — curves 'Chemoradiotherapy alone' and 'Induction chemotherapy with chemoradiotherapy' are within 4 pixels for 14 consecutive columns; inspect the source crop to confirm that neither trace changes identity



## Required Left-to-Right Scan

Inspect every overlapping window, source first, then each curve-focused overlay. Complete `scan_review.json`; acceptance is blocked by unreviewed, defective, or ambiguous windows.





## Number at Risk

![number-at-risk review](risk_table_review.png)


## Curves

- `Chemoradiotherapy alone`: 676 points, tolerance=40
- `Induction chemotherapy with chemoradiotherapy`: 715 points, tolerance=40

## Validation Issues

- `curve_identity_review`: curves 'Chemoradiotherapy alone' and 'Induction chemotherapy with chemoradiotherapy' are within 4 pixels for 14 consecutive columns; inspect the source crop to confirm that neither trace changes identity

## Files

- [digitized_curves.csv](digitized_curves.csv)
- [validation_issues.csv](validation_issues.csv)
- [quality_hotspots.json](quality_hotspots.json)
- [scan_windows.json](scan_windows/scan_windows.json)
- [scan_review.json](scan_windows/scan_review.json)
- [risk_table.csv](risk_table.csv)
- [risk_table.json](risk_table.json)
