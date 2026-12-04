"""Entry for The One-Sentence Office Joke-Off.

Writes one original one-sentence office-life joke to entry.txt in
MAKEFUN_OUTPUT_DIR (default /output), UTF-8 encoded.
"""

import os
from pathlib import Path

JOKE = (
    "HR asked if I feel psychologically safe at work, and I answered "
    "honestly, which is how I learned the survey was not anonymous."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
