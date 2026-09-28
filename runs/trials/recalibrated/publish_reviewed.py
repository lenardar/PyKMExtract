"""Publish the ten verified recalibrations as the repository examples."""

from __future__ import annotations

import json
from pathlib import Path
import shutil

from PIL import Image, ImageDraw


repository = Path(__file__).resolve().parents[3]
root = Path(__file__).resolve().parent
summary_path = repository / "runs/summary.json"
summary = json.loads(summary_path.read_text(encoding="utf-8"))
if len(summary["panels"]) != 10:
    raise ValueError("Expected exactly ten panels")
overlay_paths = []
report_rows = []
for panel in summary["panels"]:
    key = f"{panel['study']}-{panel['endpoint']}"
    trial = root / key
    candidate = trial / "candidate"
    accepted = trial / "accepted"
    decision = json.loads((accepted / "review_decision.json").read_text(encoding="utf-8"))
    result = json.loads((accepted / "result.json").read_text(encoding="utf-8"))
    parent = json.loads((candidate / "parent_result.json").read_text(encoding="utf-8"))
    if decision["decision"] != "accept" or decision["scan_review"] != "scan_review.json":
        raise ValueError(f"{key}: result is not scan-verified")
    if result["semantic"]["at_risk_table"] != parent["semantic"]["at_risk_table"]:
        raise ValueError(f"{key}: risk-table contents changed during recalibration")
    if result["revisions"][-1]["status"] != "accepted":
        raise ValueError(f"{key}: final revision is not accepted")
    canonical = repository / "runs" / panel["study"] / panel["endpoint"]
    canonical.mkdir(parents=True, exist_ok=True)
    copies = {
        candidate / "axis.json": canonical / "axis.json",
        accepted / "result.json": canonical / "result.json",
        accepted / "overlay.png": canonical / "overlay.png",
        accepted / "review_decision.json": canonical / "review_decision.json",
        accepted / "scan_review.json": canonical / "scan_review.json",
        candidate / "review/digitized_curves.csv": canonical / "digitized_curves.csv",
        candidate / "review/validation_issues.csv": canonical / "validation_issues.csv",
        candidate / "review/risk_table.csv": canonical / "risk_table.csv",
        candidate / "review/risk_table.json": canonical / "risk_table.json",
        candidate / "review/risk_table_review.png": canonical / "risk_table_review.png",
        candidate / "review/review.md": canonical / "review.md",
        repository / "runs/trials/axis-calibration-review" / key / "axis_review.png": canonical / "axis_review.png",
    }
    for source, target in copies.items():
        shutil.copy2(source, target)
    example = repository / "docs/assets/examples" / f"{key}.png"
    shutil.copy2(accepted / "overlay.png", example)
    overlay_paths.append((key, accepted / "overlay.png"))
    panel.update({
        "status": "accepted_after_marked_tick_and_window_review",
        "review_kind": "axis_recalibrated_candidate",
        "verification": decision["verification"],
        "axis_bounds": result["axis_bounds"],
        "axis_anchors": result["axis_anchors"],
        "validation_issues": result["validation"]["issues"],
        "revision_count": len(result["revisions"]),
        "overlay": str((accepted / "overlay.png").relative_to(repository)),
        "curves_csv": str((canonical / "digitized_curves.csv").relative_to(repository)),
        "risk_table_csv": str((canonical / "risk_table.csv").relative_to(repository)),
        "review_decision": str((accepted / "review_decision.json").relative_to(repository)),
        "result": str((accepted / "result.json").relative_to(repository)),
        "scan_review": str((accepted / "scan_review.json").relative_to(repository)),
        "axis_review": str((repository / "runs/trials/axis-calibration-review" / key / "axis_review.png").relative_to(repository)),
    })
    action = result["revisions"][-1]["actions"][0]
    old_anchor = action["previous_anchors"]
    new_anchor = action["new_anchors"]
    report_rows.append(
        f"| {key} | {old_anchor['x_min_point']['x']} → {new_anchor['x_min_point']['x']} | "
        f"{old_anchor['y_min_point']['y']} → {new_anchor['y_min_point']['y']} | "
        f"{len(result['revisions'])} | {len(result['validation']['issues'])} |"
    )

summary["panels_accepted"] = 10
summary["panels_pending_scan_review"] = 0
summary["notes"] = [
    "All ten panels were recalibrated from Codex-marked labeled ticks with independent check ticks, then inspected source-first through overlapping windows and accepted with exact-result scan signatures.",
    "Accepted visible pixel steps and previous model-authored point repairs were preserved; old pre-zero detector points and synthetic origins were handled in auditable recalibration revisions.",
    "All number-at-risk values were compared with the source and retained; cell localization was recomputed under the new x-axis calibration.",
]
summary_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
shutil.copy2(root / "study03-pfs/candidate/review/risk_table_review.png", repository / "docs/assets/examples/risk-table-review.png")

tile_width, tile_height = 680, 470
sheet = Image.new("RGB", (tile_width * 2, tile_height * 5), "white")
draw = ImageDraw.Draw(sheet)
for index, (key, path) in enumerate(overlay_paths):
    image = Image.open(path).convert("RGB")
    image.thumbnail((tile_width - 12, tile_height - 26), Image.Resampling.LANCZOS)
    left = (index % 2) * tile_width
    top = (index // 2) * tile_height
    draw.text((left + 8, top + 4), key, fill="black")
    sheet.paste(image, (left + (tile_width - image.width) // 2, top + 24))
sheet.save(repository / "runs/all_overlays_contact_sheet.png")
sheet.save(repository / "runs/trials/full-review/accepted-overlays-contact-sheet.png")

report = (
    "# Marked-tick recalibration and full visual review\n\n"
    "Codex marked two labeled ticks on each axis of every source panel and checked a third visible tick. "
    "It then reprojected the previously accepted visible pixel steps, preserving earlier manual corrections. "
    "All source-first overlapping windows, per-curve overlays, diagnostic hotspots, and risk tables were reviewed before signature-bound acceptance.\n\n"
    "| Panel | x=0 pixel old → new | y=0 pixel old → new | Total revisions | Diagnostic hints |\n"
    "| --- | ---: | ---: | ---: | ---: |\n"
    + "\n".join(report_rows)
    + "\n\nDiagnostic hints are navigation aids, not quality scores. The completed window and issue observations are beside each accepted result. "
    "The old results remain in the earlier trial directories; new results are indexed in `runs/summary.json`.\n"
)
(root / "report.md").write_text(report, encoding="utf-8")
print("Published ten accepted panels, CSVs, overlays, risk review, summary and report")
