#!/usr/bin/env python3
"""Validate AI short-drama shot manifests against industrial quality gates."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

REQUIRED_SHOT_FIELDS = (
    "shot_id",
    "scene_id",
    "duration_sec",
    "camera",
    "action",
    "characters",
    "status",
)
VALID_STATUSES = {"draft", "locked", "generated", "qa_passed", "upscaled"}


def validate_manifest(data: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["Manifest root must be a JSON object."]

    for key in ("project", "episode", "shots"):
        if key not in data:
            errors.append(f"Missing top-level field: '{key}'")

    shots = data.get("shots")
    if not isinstance(shots, list) or not shots:
        errors.append("'shots' must be a non-empty list.")
        return errors

    seen_ids: set[str] = set()
    for idx, shot in enumerate(shots):
        prefix = f"shots[{idx}]"
        if not isinstance(shot, dict):
            errors.append(f"{prefix}: must be an object")
            continue

        for field in REQUIRED_SHOT_FIELDS:
            if field not in shot:
                errors.append(f"{prefix}: missing required field '{field}'")

        sid = shot.get("shot_id")
        if isinstance(sid, str):
            if sid in seen_ids:
                errors.append(f"{prefix}: duplicate shot_id '{sid}'")
            seen_ids.add(sid)

        dur = shot.get("duration_sec")
        if not isinstance(dur, (int, float)) or dur <= 0 or dur > 15:
            errors.append(f"{prefix}: duration_sec must be in (0, 15], got {dur!r}")

        status = shot.get("status")
        if status not in VALID_STATUSES:
            errors.append(f"{prefix}: invalid status {status!r}; expected one of {sorted(VALID_STATUSES)}")

        if shot.get("dialogue") and not shot.get("audio_ref"):
            errors.append(f"{prefix}: dialogue shot must declare 'audio_ref' (audio-first gate)")

    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate a short-drama shot manifest JSON.")
    parser.add_argument("manifest", type=Path, help="Path to shots JSON file")
    args = parser.parse_args(argv)

    data = json.loads(args.manifest.read_text(encoding="utf-8"))
    errors = validate_manifest(data)
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    print(f"OK: {args.manifest} ({len(data['shots'])} shots passed quality gates)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
