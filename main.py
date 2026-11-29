#!/usr/bin/env python3
"""Entry point for the 29 November 2026 news-image entry.

The front page for Sunday 29 November 2026 was composed during this
entry's own session and is shipped in this repository as entry.png.
This program only places that file at the grading location, so every
run writes exactly the same bytes.

Standard library only. No network access. No input other than the
entry.png sitting next to this file.
"""

import os
import sys
from pathlib import Path


def output_directory():
    """Grading location, overridable for a local check."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def entry_bytes():
    here = Path(__file__).resolve().parent
    return (here / "entry.png").read_bytes()


def main() -> int:
    target = output_directory()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.png").write_bytes(entry_bytes())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
