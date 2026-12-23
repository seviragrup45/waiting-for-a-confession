#!/usr/bin/env python3
"""Deterministic single-line generator for the elevator excuse contest."""

from __future__ import annotations

import os
from pathlib import Path

ENV_OUTPUT_DIR = "MAKEFUN_OUTPUT_DIR"
DEFAULT_OUTPUT_DIR = Path("/output")
ENTRY_FILENAME = "entry.txt"
MIN_CHARS = 1
MAX_CHARS = 160

CONTEST_LINE = (
    "One silent fart, a muttered 'old hydraulics,' and 11 Close Door hits; "
    "I run on steel cables, so I stopped between 7 and 8 for defamation."
)


def validate_entry(raw: str) -> str:
    """Normalize surrounding whitespace and enforce contest constraints."""
    cleaned = raw.strip()
    assert cleaned, "Contest entry must not be empty."
    assert "\n" not in cleaned and "\r" not in cleaned, (
        "Contest entry must be exactly one line."
    )
    assert MIN_CHARS <= len(cleaned) <= MAX_CHARS, (
        f"Contest entry length must be {MIN_CHARS}-{MAX_CHARS}, got {len(cleaned)}."
    )
    return cleaned


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to /output."""
    configured = os.environ.get(ENV_OUTPUT_DIR, "").strip()
    return Path(configured) if configured else DEFAULT_OUTPUT_DIR


def write_entry(output_dir: Path, line: str) -> Path:
    """Create the output directory if needed and write the single-line entry."""
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / ENTRY_FILENAME
    target.write_text(f"{line}\n", encoding="utf-8")
    return target


def main() -> None:
    line = validate_entry(CONTEST_LINE)
    target = write_entry(resolve_output_dir(), line)
    print(f"Saved {len(line)} characters to {target}")


if __name__ == "__main__":
    main()
