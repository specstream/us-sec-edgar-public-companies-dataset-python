#!/usr/bin/env python3
"""Zero dependency Python 3 CLI to inspect US SEC EDGAR Public Companies and Filers 2026 (5,000 Entities) (SpecStream CC BY 4.0 sample)."""
from __future__ import annotations

import argparse
import collections
import csv
from pathlib import Path

DATA_FILE = Path(__file__).parent / "us-sec-edgar-public-companies-2026.csv"
GROUP_COL = "entity_type"


def main() -> int:
    ap = argparse.ArgumentParser(description="Inspect us-sec-edgar-public-companies-2026 sample CSV.")
    ap.add_argument("--top", type=int, default=10, help="Show top N groups by " + GROUP_COL)
    ap.add_argument("--search", type=str, default="", help="Case insensitive substring filter across all fields")
    ap.add_argument("--limit", type=int, default=5, help="Max sample rows to print")
    args = ap.parse_args()

    with DATA_FILE.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))

    if args.search:
        q = args.search.lower()
        rows = [r for r in rows if any(q in (v or "").lower() for v in r.values())]

    print(f"Dataset: us-sec-edgar-public-companies-2026")
    print(f"Matched rows: {len(rows):,}")
    if not rows:
        return 0

    counts = collections.Counter((r.get(GROUP_COL) or "Other") for r in rows)
    print(f"\nTop {args.top} by {GROUP_COL}:")
    for k, v in counts.most_common(args.top):
        print(f"  {k}: {v:,}")

    print(f"\nFirst {min(args.limit, len(rows))} rows:")
    for r in rows[: args.limit]:
        preview = {k: r[k] for k in list(r.keys())[:4]}
        print(" ", preview)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
