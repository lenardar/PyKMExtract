# Review Bundle: axis_recalibration

## Summary

- Visual acceptance: `pending model review`
- Diagnostic checks: `6/8 passed` (navigation only)
- Diagnostic issues: `3`
- Image: `study05_os.png`
- Notes: Focused on panel B (OS). Legend appears shared with panel A. At-risk table reports number at risk with cumulative number censored in parentheses; total_events_by_curve taken as final parenthetical values at 132 months.

## Citation

Not provided

## Side-by-Side Review

| Original panel | Digitization overlay |
| --- | --- |
| ![original](original.png) | ![overlay](overlay.png) |



## Required Local Reviews

Acceptance requires comparing the source-only and overlay panes for every issue ID below.

- `q001-overlap_ambiguity`: [overlap_ambiguity](quality_hotspots/q001-overlap_ambiguity.png) — curves 'Chemoradiotherapy alone' and 'Induction chemotherapy with chemoradiotherapy' are within 4 pixels for 39 consecutive columns; inspect the source crop to confirm that neither trace changes identity
- `q002-overlap_ambiguity`: [overlap_ambiguity](quality_hotspots/q002-overlap_ambiguity.png) — curves 'Chemoradiotherapy alone' and 'Induction chemotherapy with chemoradiotherapy' are within 4 pixels for 20 consecutive columns; inspect the source crop to confirm that neither trace changes identity
- `q003-curve_identity_review`: [curve_identity_review](quality_hotspots/q003-curve_identity_review.png) — curves 'Chemoradiotherapy alone' and 'Induction chemotherapy with chemoradiotherapy' are within 4 pixels for 8 consecutive columns; inspect the source crop to confirm that neither trace changes identity



## Required Left-to-Right Scan

Inspect every overlapping window, source first, then each curve-focused overlay. Complete `scan_review.json`; acceptance is blocked by unreviewed, defective, or ambiguous windows.





## Number at Risk

![number-at-risk review](risk_table_review.png)


## Curves

- `Chemoradiotherapy alone`: 664 points, tolerance=40
- `Induction chemotherapy with chemoradiotherapy`: 716 points, tolerance=40

## Validation Issues

- `overlap_ambiguity`: curves 'Chemoradiotherapy alone' and 'Induction chemotherapy with chemoradiotherapy' are within 4 pixels for 39 consecutive columns; inspect the source crop to confirm that neither trace changes identity
- `overlap_ambiguity`: curves 'Chemoradiotherapy alone' and 'Induction chemotherapy with chemoradiotherapy' are within 4 pixels for 20 consecutive columns; inspect the source crop to confirm that neither trace changes identity
- `curve_identity_review`: curves 'Chemoradiotherapy alone' and 'Induction chemotherapy with chemoradiotherapy' are within 4 pixels for 8 consecutive columns; inspect the source crop to confirm that neither trace changes identity

## Files

- [digitized_curves.csv](digitized_curves.csv)
- [validation_issues.csv](validation_issues.csv)
- [quality_hotspots.json](quality_hotspots.json)
- [scan_windows.json](scan_windows/scan_windows.json)
- [scan_review.json](scan_windows/scan_review.json)
- [risk_table.csv](risk_table.csv)
- [risk_table.json](risk_table.json)
