#!/usr/bin/env python3
"""Sync document counts, edition year ranges, and basic archive integrity checks."""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
ROOT_README = REPO_ROOT / "README.md"
GUIDE_DIR_NAME = "Apple_Platform_Security_Guide"
GUIDE_README = REPO_ROOT / GUIDE_DIR_NAME / "README.md"
GUIDE_CHECKSUMS = REPO_ROOT / GUIDE_DIR_NAME / "CHECKSUMS.txt"

# Top-level non-hidden directories that are repository tooling/notes, not document collections.
NON_COLLECTION_DIRS = {"tasks"}

SUMMARY_RE = re.compile(
    r"\*\*\d+ documents\*\* \(\*\*\d+ PDFs\*\* and \*\*\d+ Markdown docs?\*\*\) across \*\*\d+ collections\*\*"
    r"|\*\*\d+ PDFs\*\* across \*\*\d+ collections\*\*"
)
ROW_RE = re.compile(
    r"^(\|\s*\[`?(?P<name>[^\]`]+)`?\]\([^)]+/\)\s*\|\s*)\d+(\s*\|.*)$",
    re.MULTILINE,
)
YEAR_RANGE_RE = re.compile(r"\b2019[-–]\d{4}\b")


@dataclass(frozen=True)
class CollectionCounts:
    pdfs: int
    markdowns: int

    @property
    def total(self) -> int:
        return self.pdfs + self.markdowns


def scan_collections(root: Path) -> tuple[dict[str, CollectionCounts], list[str]]:
    """Return ({dir_name: CollectionCounts}, validation_errors) for document collections."""
    counts: dict[str, CollectionCounts] = {}
    errors: list[str] = []

    for entry in sorted(root.iterdir()):
        if not entry.is_dir() or entry.name.startswith(".") or entry.name in NON_COLLECTION_DIRS:
            continue

        pdfs = 0
        markdowns = 0
        for p in sorted(entry.rglob("*")):
            if not p.is_file():
                continue
            suffix = p.suffix.lower()
            if suffix == ".pdf":
                with p.open("rb") as fh:
                    if fh.read(5) != b"%PDF-":
                        errors.append(
                            f"Invalid PDF header (expected %PDF-): {p.relative_to(root)}"
                        )
                pdfs += 1
            elif suffix == ".md" and p.name.lower() != "readme.md":
                markdowns += 1

        if pdfs + markdowns > 0:
            counts[entry.name] = CollectionCounts(pdfs=pdfs, markdowns=markdowns)

    for stray in sorted(root.iterdir()):
        if stray.is_file() and stray.suffix.lower() == ".pdf":
            errors.append(
                f"PDF found in repository root instead of a collection: {stray.name}"
            )

    return counts, errors


def check_guide_checksums_bijection(guide_dir: Path, checksums_file: Path) -> list[str]:
    """Verify every guide PDF is listed once in CHECKSUMS.txt and vice versa."""
    errors: list[str] = []
    if not checksums_file.exists():
        return [f"Missing checksum manifest: {checksums_file.relative_to(REPO_ROOT)}"]

    actual = sorted(
        p.name
        for p in guide_dir.iterdir()
        if p.is_file() and p.suffix.lower() == ".pdf"
    )
    listed: list[str] = []
    for lineno, raw in enumerate(checksums_file.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split()
        if len(parts) != 2 or not re.fullmatch(r"[0-9a-f]{64}", parts[0]):
            errors.append(f"Malformed CHECKSUMS.txt line {lineno}: {raw}")
            continue
        listed.append(parts[1])

    if len(listed) != len(set(listed)):
        errors.append("Duplicate filenames found in Apple_Platform_Security_Guide/CHECKSUMS.txt")

    missing_from_manifest = sorted(set(actual) - set(listed))
    missing_from_disk = sorted(set(listed) - set(actual))
    for name in missing_from_manifest:
        errors.append(f"Guide PDF missing from CHECKSUMS.txt: {name}")
    for name in missing_from_disk:
        errors.append(f"CHECKSUMS.txt entry missing on disk: {name}")

    return errors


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


def format_summary(counts: dict[str, CollectionCounts]) -> str:
    total_pdfs = sum(c.pdfs for c in counts.values())
    total_mds = sum(c.markdowns for c in counts.values())
    total_docs = total_pdfs + total_mds
    total_collections = len(counts)
    if total_mds > 0:
        md_label = "Markdown doc" if total_mds == 1 else "Markdown docs"
        return (
            f"**{total_docs} documents** (**{total_pdfs} PDFs** and "
            f"**{total_mds} {md_label}**) across **{total_collections} collections**"
        )
    return f"**{total_pdfs} PDFs** across **{total_collections} collections**"


def update_root_readme(
    text: str, counts: dict[str, CollectionCounts], year_range: str | None
) -> tuple[str, list[str]]:
    """Return (updated_text, validation_errors)."""
    errors: list[str] = []

    updated, n = SUMMARY_RE.subn(format_summary(counts), text, count=1)
    if n == 0:
        errors.append("README.md is missing the summary document/collection count pattern.")

    seen: set[str] = set()

    def replace_row(match: re.Match[str]) -> str:
        prefix, name, suffix = match.group(1), match.group("name"), match.group(3)
        seen.add(name)
        if name not in counts:
            errors.append(f"README.md lists unknown or empty collection: {name}")
            return match.group(0)
        if name == GUIDE_DIR_NAME and year_range:
            suffix = YEAR_RANGE_RE.sub(year_range, suffix, count=1)
        return f"{prefix}{counts[name].total}{suffix}"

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
        help="Verify README files and archive integrity without modifying files.",
    )
    args = parser.parse_args()

    counts, scan_errors = scan_collections(REPO_ROOT)
    checksum_errors = check_guide_checksums_bijection(
        REPO_ROOT / GUIDE_DIR_NAME, GUIDE_CHECKSUMS
    )
    year_range = guide_year_range(REPO_ROOT / GUIDE_DIR_NAME)

    root_old = ROOT_README.read_text(encoding="utf-8")
    root_new, readme_errors = update_root_readme(root_old, counts, year_range)

    guide_old = GUIDE_README.read_text(encoding="utf-8") if GUIDE_README.exists() else None
    guide_new = update_guide_readme(guide_old, year_range) if guide_old is not None else None

    errors = scan_errors + checksum_errors + readme_errors

    changed: list[Path] = []
    if root_new != root_old:
        changed.append(ROOT_README)
    if guide_old is not None and guide_new != guide_old:
        changed.append(GUIDE_README)

    for err in errors:
        print(f"ERROR: {err}", file=sys.stderr)

    summary_plain = format_summary(counts).replace("**", "")
    suffix = f" (Platform Security Guide: {year_range})" if year_range else ""

    if args.check:
        if changed:
            for path in changed:
                print(f"OUT OF SYNC: {path.relative_to(REPO_ROOT)}", file=sys.stderr)
        if errors or changed:
            return 1
        print(f"OK: {summary_plain}{suffix}")
        return 0

    if ROOT_README in changed:
        ROOT_README.write_text(root_new, encoding="utf-8")
    if GUIDE_README in changed and guide_new is not None:
        GUIDE_README.write_text(guide_new, encoding="utf-8")

    print(f"Synced: {summary_plain}{suffix}")
    if changed:
        print("Updated:", ", ".join(str(p.relative_to(REPO_ROOT)) for p in changed))
    else:
        print("No README changes needed.")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
