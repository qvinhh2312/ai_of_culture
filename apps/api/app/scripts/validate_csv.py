"""Kiểm tra cơ bản các tệp CSV UTF-8 trong data/hue/ trước khi nhập DB.

Cách chạy:
    python apps/api/app/scripts/validate_csv.py data/hue
"""

from __future__ import annotations

import csv
import sys
from pathlib import Path

EXPECTED_HEADERS: dict[str, list[str]] = {
    "places.csv": [
        "id",
        "name",
        "alt_names",
        "type",
        "area",
        "address",
        "lat",
        "lng",
        "topics",
        "summary",
        "detail",
        "open_hours",
        "ticket_fee_vnd",
        "duration_minutes",
        "batch",
        "author",
        "reviewer",
        "checked_at",
        "status",
    ],
    "festivals.csv": [
        "id",
        "name",
        "alt_names",
        "area",
        "address",
        "lat",
        "lng",
        "topics",
        "year",
        "calendar_type",
        "period_note",
        "confirmed_start_date",
        "confirmed_end_date",
        "schedule_status",
        "activities",
        "significance",
        "source_id",
        "batch",
        "author",
        "reviewer",
        "checked_at",
        "status",
    ],
    "sources.csv": [
        "id",
        "entity_id",
        "claim_type",
        "title",
        "publisher",
        "url",
        "excerpt",
        "checked_at",
        "author",
        "reviewer",
        "status",
    ],
    "media.csv": [
        "id",
        "entity_id",
        "url",
        "caption",
        "author_credit",
        "license_type",
        "permission_status",
        "reviewer",
        "checked_at",
        "status",
    ],
    "stops.csv": [
        "place_id",
        "id",
        "name",
        "order_index",
        "visit_minutes",
        "summary_history",
        "detail_history",
        "summary_architecture",
        "detail_architecture",
        "source_id",
        "next_stop_id",
        "invite_prompt",
        "is_exit",
        "author",
        "reviewer",
        "status",
    ],
    "edges.csv": [
        "place_id",
        "from_stop_id",
        "to_stop_id",
        "walk_minutes",
        "direction_note",
        "verification_status",
        "source_id",
        "author",
        "reviewer",
        "status",
    ],
    "qa.csv": [
        "id",
        "place_id",
        "question",
        "topic",
        "depth",
        "expected_status",
        "source_id",
        "note",
        "author",
        "reviewer",
        "status",
    ],
}

VALID_STATUSES = {"nhap", "cho_kiem", "dat", "tra_lai", ""}


def validate_directory(data_dir: Path) -> list[str]:
    errors: list[str] = []
    for filename, expected_cols in EXPECTED_HEADERS.items():
        path = data_dir / filename
        if not path.exists():
            errors.append(f"Thiếu tệp {filename}")
            continue
        with path.open("r", encoding="utf-8", newline="") as fh:
            reader = csv.DictReader(fh)
            if reader.fieldnames != expected_cols:
                errors.append(
                    f"{filename}: sai header. Mong đợi {expected_cols}, nhận {reader.fieldnames}"
                )
                continue
            seen_ids: set[str] = set()
            for row_idx, row in enumerate(reader, start=2):
                status = (row.get("status") or "").strip()
                if status not in VALID_STATUSES:
                    errors.append(f"{filename}:{row_idx}: status không hợp lệ {status!r}")
                row_id = (row.get("id") or "").strip()
                if filename in {"places.csv", "festivals.csv", "sources.csv", "media.csv", "qa.csv"}:
                    if row_id and row_id in seen_ids:
                        errors.append(f"{filename}:{row_idx}: trùng ID {row_id!r}")
                    if row_id:
                        seen_ids.add(row_id)
                if filename in {"places.csv", "festivals.csv"}:
                    for coord, limit in (("lat", 90.0), ("lng", 180.0)):
                        raw_val = (row.get(coord) or "").strip()
                        if raw_val:
                            try:
                                val = float(raw_val)
                                if abs(val) > limit:
                                    errors.append(f"{filename}:{row_idx}: {coord} vượt giới hạn ({val})")
                            except ValueError:
                                errors.append(f"{filename}:{row_idx}: {coord} không phải số ({raw_val!r})")
                    if status == "dat" and not (row.get("reviewer") or "").strip():
                        errors.append(f"{filename}:{row_idx}: trạng thái 'dat' cần có người kiểm")
    return errors


def main() -> int:
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("data/hue")
    errors = validate_directory(target)
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1
    print(f"CSV OK — {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
