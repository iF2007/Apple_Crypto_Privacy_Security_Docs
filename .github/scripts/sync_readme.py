#!/usr/bin/env python3
"""Sync PDF counts and edition year ranges in README files."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
ROOT_README = REPO_ROOT / "README.md"
GUIDE_DIR_NAME = "Apple_Platform_Security_Guide"
GUIDE_README = REPO_ROOT / GUIDE_DIR_NAME / "README.md"

SUMMARY_RE = re.compile(r"\*\*\d+ PDFs\*\* across \*\*\d+ collections\*\*")
ROW_RE = re.compile(
    r"^(\|\s*\[`?(?P<name>[^\]`]+)`?\]\([^)]+/\)\s*\|\s*)\d+(\s*\|.*)$",
    re.MULTILINE,
)
YEAR_RANGE_RE = re.compile(r"\b2019[-–]\d{4}\b")


def scan_collections(root: Path) -> dict[str, int]:
    """Return {dir_name: pdf_count} for top-level directories containing PDFs."""
    counts: dict[str, int] = {}
    for entry in sorted(root.iterdir()):
        if not entry.is_dir() or entry.name.startswith("."):
            continue
        pdf_count = sum(
            1 for p in entry.rglob("*") if p.is_file() and p.suffix.lower() == ".pdf"
        )
        if pdf_count > 0:
            counts[entry.name] = pdf_count
    return counts


def guide_year_range(guide_dir: Path) -> str | None:
    """Return 'YYYY–YYYY' from leading 4-digit year prefixes of guide PDFs."""
    years = sorted(
        int(m.group(0))
        for p in guide_dir.iterdir()
        if p.is_file()
        and p.suffix.lower() == ".pdf"
        and (m := re.match(r"^\d{4}", p.name))
    )
    if not years:
        return None
    return f"{years[0]}–{years[-1]}"


def update_root_readme(
    text: str, counts: dict[str, int], year_range: str | None
) -> tuple[str, list[str]]:
    """Return (updated_text, validation_errors)."""
    errors: list[str] = []
    total_pdfs = sum(counts.values())
    total_collections = len(counts)

    updated, n = SUMMARY_RE.subn(
        f"**{total_pdfs} PDFs** across **{total_collections} collections**",
        text,
        count=1,
    )
    if n == 0:
        errors.append("README.md is missing the summary PDF/collection count pattern.")

    seen: set[str] = set()

    def replace_row(match: re.Match[str]) -> str:
        prefix, name, suffix = match.group(1), match.group("name"), match.group(3)
        seen.add(name)
        if name not in counts:
            errors.append(f"README.md lists unknown or empty collection: {name}")
            return match.group(0)
        if name == GUIDE_DIR_NAME and year_range:
            suffix = YEAR_RANGE_RE.sub(year_range, suffix, count=1)
        return f"{prefix}{counts[name]}{suffix}"

    updated = ROW_RE.sub(replace_row, updated)

    missing = sorted(set(counts) - seen)
    for name in missing:
        errors.append(f"Collection directory missing from README.md table: {name}")

    return updated, errors


def update_guide_readme(text: str, year_range: str | None) -> str:
    if not year_range:
        return text
    return YEAR_RANGE_RE.sub(year_range, text, count=1)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify README files are in sync without modifying them.",
    )
    args = parser.parse_args()

    counts = scan_collections(REPO_ROOT)
    year_range = guide_year_range(REPO_ROOT / GUIDE_DIR_NAME)

    root_old = ROOT_README.read_text(encoding="utf-8")
    root_new, errors = update_root_readme(root_old, counts, year_range)

    for stray in sorted(REPO_ROOT.iterdir()):
        if stray.is_file() and stray.suffix.lower() == ".pdf":
            errors.append(f"PDF found in repository root instead of a collection: {stray.name}")

    guide_old = GUIDE_README.read_text(encoding="utf-8") if GUIDE_README.exists() else None
    guide_new = update_guide_readme(guide_old, year_range) if guide_old is not None else None

    changed: list[Path] = []
    if root_new != root_old:
        changed.append(ROOT_README)
    if guide_old is not None and guide_new != guide_old:
        changed.append(GUIDE_README)

    for err in errors:
        print(f"ERROR: {err}", file=sys.stderr)

    if args.check:
        if changed:
            for path in changed:
                print(f"OUT OF SYNC: {path.relative_to(REPO_ROOT)}", file=sys.stderr)
        if errors or changed:
            return 1
        print(
            f"OK: {sum(counts.values())} PDFs across {len(counts)} collections"
            + (f" (Platform Security Guide: {year_range})" if year_range else "")
        )
        return 0

    if ROOT_README in changed:
        ROOT_README.write_text(root_new, encoding="utf-8")
    if GUIDE_README in changed and guide_new is not None:
        GUIDE_README.write_text(guide_new, encoding="utf-8")

    print(
        f"Synced: {sum(counts.values())} PDFs across {len(counts)} collections"
        + (f" (Platform Security Guide: {year_range})" if year_range else "")
    )
    if changed:
        print("Updated:", ", ".join(str(p.relative_to(REPO_ROOT)) for p in changed))
    else:
        print("No README changes needed.")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
