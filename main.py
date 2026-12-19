"""Entry for the make.fun judged-picture bounty.

The artwork ships beside this file as entry.png. At grading time the
program simply copies those exact bytes to the output location the
gate reads, so every run produces a byte-identical image.
"""

import os
import shutil
import struct
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1_048_576  # the gate's 1 MiB cap


def validate_artwork(source: Path) -> str | None:
    """Return a problem description, or None when the artwork passes
    the gate's shape checks: a whole PNG, exactly 1024x1024, at most
    1 MiB. Reading the IHDR chunk keeps this standard-library only.
    """
    size = source.stat().st_size
    if size == 0:
        return "artwork is empty"
    if size > MAX_BYTES:
        return f"artwork is {size} bytes, over the {MAX_BYTES}-byte cap"
    with source.open("rb") as handle:
        header = handle.read(24)
    if len(header) < 24 or not header.startswith(PNG_SIGNATURE):
        return "artwork is not a PNG file"
    if header[12:16] != b"IHDR":
        return "artwork PNG has no IHDR chunk first"
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        return f"artwork is {width}x{height}, expected 1024x1024"
    return None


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
    problem = validate_artwork(source)
    if problem is not None:
        print(problem, file=sys.stderr)
        return 1
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)
    print(f"wrote {destination} ({destination.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
