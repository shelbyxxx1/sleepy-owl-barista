#!/usr/bin/env python3
"""Copy the bundled Sleepy Owl artwork to the grader output path."""

import os
import shutil
import sys
from pathlib import Path


def output_directory() -> Path:
    """Return the configured output directory, defaulting to /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


def main() -> int:
    repo_dir = Path(__file__).resolve().parent
    asset = repo_dir / "asset.png"
    if not asset.is_file():
        print(f"missing bundled artwork: {asset}", file=sys.stderr)
        return 1
    with asset.open("rb") as artwork:
        signature = artwork.read(8)
    if signature != b"\x89PNG\r\n\x1a\n":
        print("bundled artwork is not a PNG", file=sys.stderr)
        return 1

    destination_dir = output_directory()
    destination_dir.mkdir(parents=True, exist_ok=True)
    destination = destination_dir / "entry.png"
    if destination.exists() or destination.is_symlink():
        destination.unlink()
    shutil.copyfile(asset, destination)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
