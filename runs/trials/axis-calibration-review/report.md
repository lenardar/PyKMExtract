# Axis calibration review of all ten KM panels

Codex marked two labeled ticks per axis from each source image and used a third tick on each axis as an independent check. The calibration images and JSON files are in the sibling panel directories. All ten independent x and y checks differ from the two-point prediction by at most one source pixel. This confirms local tick spacing; the source-only visual review remains necessary to catch a pair of consistently misplaced marks.

| Panel | Prior x=0 pixel → marked x=0 pixel | Prior y=0 pixel → marked y=0 pixel | Main finding |
| --- | ---: | ---: | --- |
| study01/os | 122 → 123 | 287 → 272 | The visible 0% gridline is 15 px above the bottom axis line. |
| study01/pfs | 120 → 120 | 291 → 277 | The visible 0% gridline is 14 px above the bottom axis line. |
| study02/os | 143 → 162 | 281 → 281 | The printed 0-month tick is 19 px right of the plot's left edge. |
| study02/pfs | 148 → 162 | 280 → 281 | The printed 0-month tick is 14 px right of the plot's left edge. |
| study03/os | 114 → 115 | 221 → 221 | The tick and plot edge are approximately aligned. |
| study03/pfs | 96 → 99 | 220 → 220 | The 0-month tick is about 3 px right of the detected left edge. |
| study04/os | 75 → 79 | 315 → 315 | The 0-month tick is about 4 px right of the detected left edge. |
| study04/pfs | 76 → 80 | 314 → 314 | The 0-month tick is about 4 px right of the detected left edge. |
| study05/os | 192 → 192 | 398 → 398 | The tick and plot edge agree at this resolution. |
| study05/pfs | 192 → 192 | 384 → 384 | The tick and plot edge agree at this resolution; the 100% mark is about 2 px below the prior top anchor. |

The negative values reported at some plot-frame intersections are extrapolations from labeled ticks. They are evidence that the frame corner should not be treated as the zero mark, not claims that negative survival was plotted.

Each panel also has a fresh `extraction/overlay.png` made with the new calibration. Those overlays were **test candidates**, not accepted replacements. In particular, fresh extraction did not carry forward earlier model-authored curve repairs; the dense early traces of study01/pfs and study03/pfs visibly needed those edits again. The later [recalibration review](../recalibrated/report.md) instead reprojected the previously accepted pixel traces, preserved the repairs, rescanned every panel, and published new accepted results in `runs/summary.json`.
