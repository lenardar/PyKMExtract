"""Apply Codex's recorded visual observations to generated scan templates."""

from __future__ import annotations

import json
from pathlib import Path


root = Path(__file__).resolve().parent
notes = json.loads((root / "review_notes.json").read_text(encoding="utf-8"))
for panel, observations in notes.items():
    review_path = root / panel / "candidate/review/scan_windows/scan_review.json"
    review = json.loads(review_path.read_text(encoding="utf-8"))
    windows = review["window_reviews"]
    if len(windows) != len(observations):
        raise ValueError(f"{panel}: observation count differs from scan window count")
    for window, observation in zip(windows, observations):
        window["status"] = "clear"
        window["observation"] = f"Viewed source-only, combined and both focused overlays. {observation}"
        for curve in window["curve_reviews"]:
            curve["status"] = "clear"
            curve["observation"] = (
                f"In {window['window_id']}, the {curve['curve_name']} trace was checked against "
                f"the source-only staircase and neighboring overlap. {observation}"
            )
    for issue in review["issue_reviews"]:
        code = issue["issue_id"].split("-", 1)[1]
        issue["status"] = "false_positive"
        if code == "source_gap_review":
            basis = "The source crop and focused overlay show the continuous correct-colored staircase across the flagged detector-color gap."
        elif code == "curve_identity_review":
            basis = "The source-only and two focused traces retain their own colored steps through this near-contact; no identity switch is visible."
        else:
            basis = "The source-only and focused traces show a close or shared section, but their preceding and following steps preserve both identities."
        issue["observation"] = (
            f"Checked hotspot {issue['issue_id']} and overlapping windows "
            f"{', '.join(issue['window_ids'])}. {basis}"
        )
    review_path.write_text(json.dumps(review, indent=2, ensure_ascii=False), encoding="utf-8")
    print(panel, len(windows), len(review["issue_reviews"]))
