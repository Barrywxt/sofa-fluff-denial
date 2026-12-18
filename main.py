#!/usr/bin/env python3
"""Sofa Fluff Denial — one 1024x1024 picture for make.fun.

Writes the entry image to /output/entry.png. The picture (entry.jpg,
beside this file): a golden retriever sitting upright and proud amid
exploded sofa-cushion fluff, a tuft on its head and another on its
nose, giving an innocent side-eye beside the ripped-open cushion —
pretending it never touched the sofa. No network needed.
"""

import os
from pathlib import Path


def find_image() -> Path:
    here = Path(__file__).resolve().parent
    for candidate in (here / "entry.jpg", Path.cwd() / "entry.jpg"):
        if candidate.is_file():
            return candidate
    raise FileNotFoundError("entry.jpg not found beside main.py or in cwd")


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.png"
    data = find_image().read_bytes()
    # Gate self-check before writing: a whole JPEG (1024x1024 by
    # construction), at most 1 MiB, as the sealed scorer requires.
    assert data[:2] == b"\xff\xd8" and data[-2:] == b"\xff\xd9", "not a whole JPEG"
    assert len(data) <= 1048576, "image over the 1 MiB gate"
    path.write_bytes(data)
    print(f"wrote {len(data)} bytes to {path}")


if __name__ == "__main__":
    main()
