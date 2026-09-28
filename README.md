# KM Curve Digitizer Skill

This repository contains the installable Codex skill in [`km-curve-digitizer/`](km-curve-digitizer/).

The skill lets the calling model inspect Kaplan-Meier figures, operate focused editing tools, and verify structured curve and number-at-risk outputs. Deterministic code handles measurement and auditable mutations; the model retains review and editing authority. It intentionally does not reconstruct individual patient data or fit survival models.

Before tracing a curve, Codex marks two visible labeled ticks on each axis, checks a third tick when available, and reviews a calibration image. This keeps the printed tick values separate from the point where the axis lines meet, which may not represent zero.

## Axis calibration and correction

Codex first marks the printed tick positions, then checks the generated calibration image against the source. In this Study 01 OS example, orange dots mark the chosen tick values, green squares show independent check ticks, and the blue rectangle marks the plot area. The note below the image reports what the axis-line intersection implies; it is not automatically treated as `(0, 0)`.

<p align="center">
  <a href="runs/study01/os/axis_review.png"><img src="runs/study01/os/axis_review.png" alt="Study 01 OS axis review with labeled tick marks, check ticks, and plot bounds" width="960"></a>
</p>

If a tick or plot boundary is misplaced, Codex corrects the marks and reviews the new calibration before accepting the result. For an already edited curve, recalibration preserves its accepted pixel trace rather than replacing it with a fresh automatic extraction. The corrected coordinates are then checked against the source in the overlay and left-to-right scan windows.

<p align="center">
  <a href="runs/study01/os/overlay.png"><img src="runs/study01/os/overlay.png" alt="Study 01 OS source figure with the digitized step curves overlaid after calibration" width="960"></a>
</p>

See the [axis calibration workflow](km-curve-digitizer/references/axis-calibration.md) for the marks, checks, and correction commands.

## Reviewed examples

These ten overlays are the current accepted OS and PFS results for the five bundled development figures. All were recalibrated from Codex-marked labeled ticks and then checked left-to-right against overlapping source-image windows. Earlier point-by-point corrections were retained. The dashed traces are the digitized step curves; each underlying figure and number-at-risk table remains visible for direct visual verification.

| Study | OS | PFS |
| --- | --- | --- |
| 01 | [![Study 01 OS](docs/assets/examples/study01-os.png)](docs/assets/examples/study01-os.png) | [![Study 01 PFS](docs/assets/examples/study01-pfs.png)](docs/assets/examples/study01-pfs.png) |
| 02 | [![Study 02 OS](docs/assets/examples/study02-os.png)](docs/assets/examples/study02-os.png) | [![Study 02 PFS](docs/assets/examples/study02-pfs.png)](docs/assets/examples/study02-pfs.png) |
| 03 | [![Study 03 OS](docs/assets/examples/study03-os.png)](docs/assets/examples/study03-os.png) | [![Study 03 PFS](docs/assets/examples/study03-pfs.png)](docs/assets/examples/study03-pfs.png) |
| 04 | [![Study 04 OS](docs/assets/examples/study04-os.png)](docs/assets/examples/study04-os.png) | [![Study 04 PFS](docs/assets/examples/study04-pfs.png)](docs/assets/examples/study04-pfs.png) |
| 05 | [![Study 05 OS](docs/assets/examples/study05-os.png)](docs/assets/examples/study05-os.png) | [![Study 05 PFS](docs/assets/examples/study05-pfs.png)](docs/assets/examples/study05-pfs.png) |

The corresponding structured outputs and signature-bound review decisions are indexed in [`runs/summary.json`](runs/summary.json).
Each panel's current data and evidence live together under `runs/studyXX/os/` or `runs/studyXX/pfs/`: `result.json`, exports, overlay, axis marks, and review decision. [`runs/summary.json`](runs/summary.json) is only a short index, not another copy of the results.

## Number-at-risk tables

The skill extracts the printed number-at-risk table independently from the survival curves. Each cell retains a stable ID, curve and time-column identity, confidence, and—when localization is reliable—its source-image pixel bounds. Results are available as long-format CSV and structured JSON for direct use in downstream reconstruction workflows.

The review artifact keeps the source evidence and structured result together: orange boxes show the localized source cells and stable IDs, while the lower table shows the exported values.

<p align="center">
  <img src="docs/assets/examples/risk-table-review.png" alt="Number-at-risk source localization and structured extraction review" width="960">
</p>

<p align="center"><em>Study 03 PFS: localized source cells and the corresponding auditable table output.</em></p>

Codex can inspect the full table or enlarge one ambiguous cell, then set or clear that cell without shifting neighboring columns. It can also correct a shared time column. Every change preserves the parent result and records the previous value in revision history; counts are never inferred from curve height or silently interpolated.

- [Example risk-table CSV](runs/study03/pfs/risk_table.csv)
- [Risk-table inspection and correction workflow](km-curve-digitizer/references/risk-table.md)

## Skill layout

```text
km-curve-digitizer/
├── SKILL.md
├── agents/openai.yaml
├── references/
│   ├── agent-loop.md
│   ├── axis-calibration.md
│   ├── correction-schema.md
│   ├── risk-table.md
│   └── semantic-schema.md
└── scripts/
    ├── extract_km.py
    ├── calibrate_axis.py
    ├── recalibrate_result.py
    ├── refine_km.py
    ├── requirements.txt
    └── km_digitizer/          # internal implementation, not a public package
```

The repository-level `tests/`, `images/`, and `runs/` directories are development fixtures and reviewed example outputs. They are not required when installing the skill folder. The installed skill can extract both curve coordinates and long-format number-at-risk tables, with auditable edits for either output. Codex supplies semantic JSON from its own image inspection; the skill does not call an external model.

## Development checks

```bash
python3 -m unittest discover -s tests -t . -v
python3 /path/to/skill-creator/scripts/quick_validate.py km-curve-digitizer
```

See [`km-curve-digitizer/SKILL.md`](km-curve-digitizer/SKILL.md) for the agent-facing workflow.
