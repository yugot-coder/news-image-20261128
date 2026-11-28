#!/usr/bin/env python3
"""Ship the finished poster for news-image-20261128.

The poster itself was painted ahead of time by draw.py (a Pillow
program run while this entry was built) and is stored next to this
file as entry.png. The sandbox that grades entries installs no
third-party packages, so this entrypoint stays inside the standard
library and does the simplest honest thing: it copies the stored
picture, byte for byte, into the output directory.

Before copying, it checks the stored file really is a PNG (its
eight magic bytes) and, after copying, it confirms the copy is the
same length as the original, so a truncated or damaged file fails
loudly instead of silently shipping a broken poster. Two runs
therefore always produce identical output, because the output is
the stored picture itself.

Where the picture goes: the MAKEFUN_OUTPUT_DIR environment
variable wins when it is set; otherwise /output when that directory
exists; otherwise the directory this file lives in.
"""

import hashlib
import os
import sys
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def poster_path():
    return Path(__file__).resolve().parent / "entry.png"


def destination_dir():
    wanted = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if wanted:
        return Path(wanted)
    if Path("/output").is_dir():
        return Path("/output")
    return Path(__file__).resolve().parent


def copy_poster():
    source = poster_path()
    if not source.is_file():
        print("error: entry.png is missing beside main.py", file=sys.stderr)
        return 1
    picture = source.read_bytes()
    if picture[:8] != PNG_MAGIC:
        print("error: entry.png does not start with a PNG signature", file=sys.stderr)
        return 1
    target_dir = destination_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.png"
    target.write_bytes(picture)
    if target.stat().st_size != len(picture):
        print("error: copied poster is not the same size as the original", file=sys.stderr)
        return 1
    if hashlib.sha256(target.read_bytes()).hexdigest() != hashlib.sha256(picture).hexdigest():
        print("error: copied poster differs from the original", file=sys.stderr)
        return 1
    print(f"copied {source} -> {target} ({len(picture)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(copy_poster())
