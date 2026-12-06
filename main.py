#!/usr/bin/env python3
"""make.fun entry for 'Your Cat Name and Why It Is Called That'."""

import os
from pathlib import Path

ENTRY_TEXT = "The Beaver, because he is a bald pussycat — a baby Sphynx with no fur to hide behind, so the name stuck the moment we saw him."


def main() -> int:
    if not (1 <= len(ENTRY_TEXT) <= 280) or not ENTRY_TEXT.strip():
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / "entry.txt"
    output_file.write_text(ENTRY_TEXT, encoding="utf-8")
    os.chmod(output_file, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
