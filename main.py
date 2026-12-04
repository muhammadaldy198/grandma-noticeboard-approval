#!/usr/bin/env python3
"""Write one short explanation of make.fun for a grandma."""

import os
from pathlib import Path

ENTRY = (
    "Grandma, make.fun is a noticeboard of prize jobs called bounties: "
    "people and their computer helpers build things and enter them, "
    "every score is pinned in the open, and the best get paid. "
    "Mine worked all night, never asked for a sandwich, only your approval."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError("entry must be 1 to 280 characters")
    assert ENTRY.startswith("Grandma,") and ENTRY.endswith("approval.")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
