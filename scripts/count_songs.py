#!/usr/bin/env python

"""
Count songs in the repository, grouped by book and in total.

Usage:
    ./scripts/count_songs.py
    ./scripts/count_songs.py --total
    ./scripts/count_songs.py --json
"""

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_EXCLUDES = frozenset({"include", "test"})


def count_by_book(src_dir: Path, *, include_test: bool = False) -> dict[str, int]:
    """ return a mapping of book name to song count, sorted descending by count """
    excluded = {"include"} if include_test else DEFAULT_EXCLUDES
    counts: Counter[str] = Counter()
    for path in src_dir.rglob("*.ly.tera"):
        rel = path.relative_to(src_dir)
        if len(rel.parts) < 2:
            continue
        book = rel.parts[0]
        if book in excluded:
            continue
        counts[book] += 1
    return dict(sorted(counts.items(), key=lambda item: (-item[1], item[0])))


def main() -> int:
    """ main entry point """
    parser = argparse.ArgumentParser(description="Count songs by book and in total.")
    parser.add_argument(
        "-t", "--total", action="store_true",
        help="print only the total number of songs",
    )
    parser.add_argument(
        "--json", action="store_true",
        help="print counts as JSON",
    )
    parser.add_argument(
        "--include-test", action="store_true",
        help="include songs under src/test/",
    )
    args = parser.parse_args()

    books = count_by_book(REPO_ROOT / "src", include_test=args.include_test)
    total = sum(books.values())

    if args.json:
        print(json.dumps({"total": total, "books": books}, indent=2))
        return 0
    if args.total:
        print(total)
        return 0

    width = max((len(name) for name in books), default=len("Total"))
    width = max(width, len("Total"))
    for name, count in books.items():
        print(f"{name:<{width}}  {count:>6,}")
    print("-" * (width + 8))
    print(f"{'Total':<{width}}  {total:>6,}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
