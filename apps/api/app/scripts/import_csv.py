"""Nhập dữ liệu đã qua kiểm duyệt (status='dat') từ data/hue/*.csv.

Cách chạy:
    # Kiểm tra trước (không ghi DB):
    python apps/api/app/scripts/import_csv.py data/hue --dry-run

    # Sau khi Bách nối PostgreSQL repository & cài psycopg:
    python apps/api/app/scripts/import_csv.py data/hue --apply
"""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

from validate_csv import validate_directory

IMPORT_ORDER = [
    "places.csv",
    "festivals.csv",
    "sources.csv",
    "media.csv",
    "stops.csv",
    "edges.csv",
    "qa.csv",
]


def load_approved_rows(csv_path: Path) -> tuple[list[dict[str, str]], int]:
    approved: list[dict[str, str]] = []
    skipped = 0
    with csv_path.open("r", encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            if (row.get("status") or "").strip() == "dat":
                approved.append(row)
            else:
                skipped += 1
    return approved, skipped


def main() -> int:
    parser = argparse.ArgumentParser(description="Nhập CSV đã duyệt (status='dat') vào Văn Du Huế.")
    parser.add_argument("data_dir", nargs="?", default="data/hue", help="Thư mục chứa tệp CSV UTF-8")
    parser.add_argument("--dry-run", action="store_true", help="Chỉ kiểm tra và đếm số dòng đạt")
    parser.add_argument("--apply", action="store_true", help="Ghi vào PostgreSQL (chờ nối DB repo ở P2)")
    args = parser.parse_args()

    data_dir = Path(args.data_dir)
    errors = validate_directory(data_dir)
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    print(f"Kiểm tra CSV đạt — {data_dir}")
    for filename in IMPORT_ORDER:
        approved, skipped = load_approved_rows(data_dir / filename)
        print(f"  {filename}: {len(approved)} dòng 'dat', bỏ qua {skipped} dòng chưa đạt")

    if args.apply and not args.dry_run:
        print(
            "NOTE: Bước ghi trực tiếp vào PostgreSQL chưa bật (cần nối DB repository của Bách trong P1/P2).",
            file=sys.stderr,
        )
        return 2

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
