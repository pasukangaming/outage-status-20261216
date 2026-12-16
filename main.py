# SPDX-License-Identifier: MIT
"""Write the one calm 3 A.M. outage status line to the output directory."""

import os
from pathlib import Path

ENTRY = "Production is down at 3 a.m., but calm is up: we're on it, no action needed—go back to sleep, we'll bring the fix and the coffee."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    written = output_path.read_text(encoding="utf-8")
    assert written == ENTRY + "\n", "entry.txt verification failed"
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"


if __name__ == "__main__":
    main()
