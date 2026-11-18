#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Atsunari Sugano and contributors
"""Extract a public editorial manifest and narration from a Markdown storyboard.

This helper does not call AI services, generate audio/video, or record human
review or approval. Its output is an editorial aid, not a vendor API payload.
"""

import argparse
import csv
import hashlib
import json
import re
from pathlib import Path

SCENES = {
    "S01": {"claims": ["C06"], "purpose": "project introduction"},
    "S02": {"claims": ["C01", "C03"], "purpose": "user and task"},
    "S03": {"claims": ["C07"], "purpose": "public references"},
    "S04": {"claims": ["C06"], "purpose": "human-led workflow"},
    "S05": {"claims": ["C06"], "purpose": "core process"},
    "S06": {"claims": ["C06"], "purpose": "documented revision"},
    "S07": {"claims": ["C04"], "purpose": "domestic model and planned tests"},
    "S08": {"claims": ["C05"], "purpose": "reported trials and evaluation plan"},
    "S09": {"claims": ["C08"], "purpose": "future regional validation"},
}

HEADING = re.compile(r"^### (S\d{2})｜(\d+:\d{2})–(\d+:\d{2})　(.+)$", re.MULTILINE)


def to_seconds(value: str) -> int:
    minutes, seconds = map(int, value.split(":"))
    if seconds >= 60:
        raise ValueError(f"Invalid timestamp: {value}")
    return minutes * 60 + seconds


def extract(source: Path) -> dict:
    raw = source.read_bytes()
    text = raw.decode("utf-8-sig")
    headings = list(HEADING.finditer(text))
    if len(headings) != 9:
        raise ValueError(f"Expected 9 scene headings; found {len(headings)}")

    scenes = []
    previous_end = 0
    for index, heading in enumerate(headings, start=1):
        scene_id, start, end, title = heading.groups()
        expected = f"S{index:02d}"
        if scene_id != expected:
            raise ValueError(f"Scene order mismatch: expected {expected}, found {scene_id}")
        start_sec, end_sec = to_seconds(start), to_seconds(end)
        if start_sec != previous_end or end_sec <= start_sec:
            raise ValueError("Scene windows must be positive and contiguous")
        previous_end = end_sec
        stop = headings[index].start() if index < len(headings) else len(text)
        body = text[heading.end():stop]
        marker = "**ナレーション**"
        if marker not in body:
            raise ValueError(f"Narration missing: {scene_id}")
        narration = body.split(marker, 1)[1].strip().split("\n\n", 1)[0]
        if not narration or narration.startswith("**"):
            raise ValueError(f"Narration paragraph missing: {scene_id}")
        scenes.append({
            "scene_id": scene_id,
            "start": start,
            "end": end,
            "start_seconds": start_sec,
            "end_seconds": end_sec,
            "duration_seconds": end_sec - start_sec,
            "title": title,
            "narration": narration,
            "claim_ids": SCENES[scene_id]["claims"],
            "purpose": SCENES[scene_id]["purpose"],
            "production_status": "storyboard_only_media_not_created",
        })
        previous_end = end_sec

    if previous_end != 170:
        raise ValueError(f"Expected target duration 170 seconds; got {previous_end}")
    return {
        "schema_version": "1.0",
        "scenario_version": "v3.0-public",
        "artifact_kind": "editorial_manifest_not_vendor_api_payload",
        "source_file": source.name,
        "source_sha256": hashlib.sha256(raw).hexdigest(),
        "target_duration_seconds": 170,
        "maximum_duration_seconds": 180,
        "audio_generated": False,
        "video_generated": False,
        "scenes": scenes,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", required=True, type=Path)
    parser.add_argument("--out-dir", required=True, type=Path)
    args = parser.parse_args()
    manifest = extract(args.source)
    args.out_dir.mkdir(parents=True, exist_ok=True)
    (args.out_dir / "scene_manifest_v3.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (args.out_dir / "narration_v3.txt").write_text(
        "\n\n".join(scene["narration"] for scene in manifest["scenes"]) + "\n",
        encoding="utf-8",
    )
    fields = ["scene_id", "start", "end", "duration_seconds", "title", "claim_ids", "purpose", "production_status"]
    with (args.out_dir / "scene_index.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        for scene in manifest["scenes"]:
            row = {key: scene[key] for key in fields}
            row["claim_ids"] = ";".join(row["claim_ids"])
            writer.writerow(row)
    print(f"Extracted {len(manifest['scenes'])} contiguous scenes ({manifest['target_duration_seconds']}s); no audio/video generated.")


if __name__ == "__main__":
    main()
