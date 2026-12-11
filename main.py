#!/usr/bin/env python3
"""Print a three-ingredient home recipe that tastes expensive.

Exactly three ingredients, one line, at most 160 characters.
Standard library only, no network, identical output on every run.
"""

import os
from pathlib import Path

# Three ingredients only: eggs, brown butter, white miso.
# The luxury is technique, not shopping: brown the butter until it
# foams and smells nutty, keep the eggs soft for exactly 90 seconds,
# and let miso supply the salt and deep umami off the heat.
LINE = (
    "Soft-scramble 3 eggs in 20g foaming brown butter 90 seconds, "
    "fold in 15g white miso off heat—silky, nutty, umami-rich, "
    "like a $28 brunch plate."
)


def output_directory() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    mounted = Path("/output")
    if mounted.is_dir():
        return mounted
    return Path.cwd() / "output"


def main() -> int:
    assert "\n" not in LINE, "entry must be one line"
    assert len(LINE) <= 160, f"entry is {len(LINE)} chars, max 160"
    destination = output_directory()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
