"""Entry for the make.fun judged-picture bounty.

The artwork ships beside this file as entry.png. At grading time the
program simply copies those exact bytes to the output location the
gate reads, so every run produces a byte-identical image.
"""

import os
import shutil
import sys
from pathlib import Path


def output_path() -> Path:
    """Where the grader expects the finished picture."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.png"
    return Path("/output/entry.png")


def main() -> int:
    source = Path(__file__).resolve().parent / "entry.png"
    if not source.is_file():
        print(f"missing artwork: {source}", file=sys.stderr)
        return 1
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)
    print(f"wrote {destination} ({destination.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
