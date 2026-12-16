# SPDX-License-Identifier: MIT
"""Emit a single calm status line for a 3 A.M. production outage.

The line is written to ``entry.txt`` inside the directory named by
``MAKEFUN_OUTPUT_DIR`` (falling back to ``/output``), then read back
to confirm the file on disk matches exactly.
"""

import os
from pathlib import Path

ENTRY = "Production is down at 3 a.m., but calm is up: we're on it, no action needed—go back to sleep, we'll bring the fix and the coffee."


def validate(entry: str) -> None:
    """Enforce the competition gate before anything is written."""
    assert entry == entry.strip(), "status line must not have outer whitespace"
    assert "\n" not in entry and "\r" not in entry, "status line must be one line"
    assert 1 <= len(entry) <= 140, f"gate is 1-140 chars, got {len(entry)}"


def main() -> None:
    validate(ENTRY)

    # Resolve the destination, honouring the runner-provided directory.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")

    # Verify what landed on disk, not just what we meant to write.
    written = output_path.read_text(encoding="utf-8")
    assert written == ENTRY + "\n", "entry.txt verification failed"


if __name__ == "__main__":
    main()
