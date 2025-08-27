#!/usr/bin/env python3
from __future__ import annotations
import argparse
import re
import sys
from pathlib import Path
from typing import List, Tuple

# ────────────────────────────── Configuration ────────────────────────────────
DEFAULT_DIRS = [
    Path("docs") / "llm" / "results" / "easyocr_llama3.1_8b",
    Path("docs") / "llm" / "results" / "easyocr_qwen3_8b",
]
DEFAULT_OUTPUT = Path("docs") / "llm" / "results" / "begruendung_nachweis_auszug.md"

# ────────────────────────────── Table Parsing ────────────────────────────────
_HEADER_PATTERN = re.compile(r"\|\s*Anforderung\s*\|.*?Begründung\s*\|.*?Textzitat/Nachweis\s*\|", re.IGNORECASE)
_SEP_PATTERN = re.compile(r"^\|(?:\s*-+\s*\|)+\s*$")
_CELL_SPLIT = re.compile(r"\|")


def _split_row(line: str) -> List[str]:
    """Splits a Markdown table row into trimmed cell values (header & data)."""
    # Drop leading/trailing pipe so the result starts/ends with a cell value.
    parts = _CELL_SPLIT.split(line.strip().strip("|"))
    return [p.strip() for p in parts]


def _extract_rows(lines: List[str]) -> List[Tuple[str, str]]:
    """Returns (Begründung, Nachweis) tuples from the table starting at *lines[0]*."""
    header_cells = _split_row(lines[0])
    try:
        b_idx = header_cells.index("Begründung")
        n_idx = header_cells.index("Textzitat/Nachweis")
    except ValueError:
        return []  # Unexpected header layout – skip table.

    rows: List[Tuple[str, str]] = []
    # Start after header + separator row (usually at index 1)
    for data_line in lines[2:]:
        if not data_line.lstrip().startswith("|"):
            break  # End of table.
        cells = _split_row(data_line)
        if len(cells) <= max(b_idx, n_idx):
            continue  # Malformed row – skip.
        begruendung = cells[b_idx]
        nachweis = cells[n_idx]
        rows.append((begruendung, nachweis))
    return rows


# ────────────────────────────── File Processing ──────────────────────────────

def extract_from_file(path: Path) -> List[Tuple[str, str]]:
    """Parses *path* and extracts Begründung & Nachweis rows (if any)."""
    try:
        text = path.read_text(encoding="utf-8")
    except Exception as exc:  # pragma: no cover
        print(f"⚠️  {path}: {exc}", file=sys.stderr)
        return []

    lines = text.splitlines()
    for idx, line in enumerate(lines):
        if _HEADER_PATTERN.search(line):
            # Collect consecutive table lines.
            table_block = []
            for l in lines[idx:]:
                table_block.append(l)
                if l and not l.lstrip().startswith("|"):
                    break  # End of table.
            return _extract_rows(table_block)
    return []  # No matching table found.


# ────────────────────────────── Markdown Writer ──────────────────────────────

def write_markdown(aggregated: dict[Path, List[Tuple[str, str]]], outfile: Path) -> None:
    """Writes *aggregated* content to *outfile* as Markdown."""
    with outfile.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write("# Auszug: Begründung und Nachweis\n\n")
        for src, rows in aggregated.items():
            if not rows:
                continue
            fh.write(f"## {src.as_posix()}\n\n")
            fh.write("| Begründung | Textzitat/Nachweis |\n")
            fh.write("| ----------- | ------------------ |\n")
            for begruendung, nachweis in rows:
                # Escape pipe characters so the table stays intact.
                begruendung = begruendung.replace("|", "\\|")
                nachweis = nachweis.replace("|", "\\|")
                fh.write(f"| {begruendung} | {nachweis} |\n")
            fh.write("\n")
    print(f"✅  Markdown written to {outfile}")


# ─────────────────────────────────── CLI ──────────────────────────────────────

def cli(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Extract Begründung & Nachweis columns from guideline tables.")
    parser.add_argument(
        "-d",
        "--dir",
        dest="dirs",
        metavar="PATH",
        type=Path,
        action="append",
        help="Additional directory to scan (can be used multiple times).",
    )
    parser.add_argument(
        "-o",
        "--output",
        dest="output",
        metavar="FILE",
        type=Path,
        default=DEFAULT_OUTPUT,
        help=f"Output Markdown file (default: {DEFAULT_OUTPUT})",
    )
    args = parser.parse_args(argv)

    dirs = args.dirs or []
    # Prepend defaults so user-supplied dirs override path collisions.
    dirs = DEFAULT_DIRS + dirs

    aggregated: dict[Path, List[Tuple[str, str]]] = {}
    for directory in dirs:
        for md_file in sorted(directory.glob("*.md")):
            rows = extract_from_file(md_file)
            if rows:
                aggregated[md_file] = rows

    if not aggregated:
        print("⚠️  No matching tables found in the given directories.")
        sys.exit(1)

    write_markdown(aggregated, args.output)


if __name__ == "__main__":  # pragma: no cover
    cli()
