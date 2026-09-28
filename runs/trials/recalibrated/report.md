# Marked-tick recalibration and full visual review

Codex marked two labeled ticks on each axis of every source panel and checked a third visible tick. It then reprojected the previously accepted visible pixel steps, preserving earlier manual corrections. All source-first overlapping windows, per-curve overlays, diagnostic hotspots, and risk tables were reviewed before signature-bound acceptance.

| Panel | x=0 pixel old → new | y=0 pixel old → new | Total revisions | Diagnostic hints |
| --- | ---: | ---: | ---: | ---: |
| study01-os | 122 → 123 | 287 → 272 | 1 | 7 |
| study01-pfs | 120 → 120 | 291 → 277 | 3 | 3 |
| study02-os | 143 → 162 | 281 → 281 | 1 | 3 |
| study02-pfs | 148 → 162 | 280 → 281 | 1 | 0 |
| study03-os | 114 → 115 | 221 → 221 | 1 | 0 |
| study03-pfs | 96 → 99 | 220 → 220 | 3 | 0 |
| study04-os | 75 → 79 | 315 → 315 | 3 | 9 |
| study04-pfs | 76 → 80 | 314 → 314 | 2 | 2 |
| study05-os | 192 → 192 | 398 → 398 | 1 | 3 |
| study05-pfs | 192 → 192 | 384 → 384 | 1 | 1 |

Diagnostic hints are navigation aids, not quality scores. The completed window and issue observations are beside each accepted result. The old results remain in the earlier trial directories; new results are indexed in `runs/summary.json`.
