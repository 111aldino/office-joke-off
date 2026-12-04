"""Entry for The One-Sentence Office Joke-Off.

Writes one original one-sentence office-life joke to entry.txt in
MAKEFUN_OUTPUT_DIR (default /output), UTF-8 encoded.

The joke text is validated against the bounty gate (1-199 characters,
not whitespace-only, single line) before anything is written, so a bad
edit fails loudly instead of producing an invalid entry file.
"""

import os
import sys
from pathlib import Path

JOKE = (
    "HR asked if I feel psychologically safe at work, and I answered "
    "honestly, which is how I learned the survey was not anonymous."
)

MIN_LENGTH = 1
MAX_LENGTH = 199
ENTRY_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


class EntryValidationError(ValueError):
    """Raised when the entry text violates the bounty gate."""


def validate_entry_text(text: str) -> str:
    """Return *text* unchanged if it passes the gate, else raise.

    Gate rules: 1-199 characters, not whitespace-only, single line
    (no carriage returns or newlines).
    """
    if not isinstance(text, str):
        raise EntryValidationError(
            f"entry text must be a string, got {type(text).__name__}"
        )
    if not (MIN_LENGTH <= len(text) <= MAX_LENGTH):
        raise EntryValidationError(
            f"entry text is {len(text)} chars, gate is "
            f"{MIN_LENGTH}-{MAX_LENGTH}"
        )
    if not text.strip():
        raise EntryValidationError("entry text must not be only whitespace")
    if "\r" in text or "\n" in text:
        raise EntryValidationError("entry text must be a single line")
    return text


def build_entry_text() -> str:
    """Build and validate the entry text to be written."""
    return validate_entry_text(JOKE)


def resolve_output_dir(output_dir: Path | None = None) -> Path:
    """Resolve the output directory from the argument or environment.

    Falls back to /output when MAKEFUN_OUTPUT_DIR is unset or blank.
    """
    if output_dir is not None:
        return Path(output_dir)
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(raw) if raw else Path(DEFAULT_OUTPUT_DIR)


def write_entry(output_dir: Path | None = None) -> Path:
    """Validate the joke and write it to entry.txt; return the path.

    Raises EntryValidationError for gate violations and OSError (with
    the target path in the message) for filesystem failures.
    """
    text = build_entry_text()
    target_dir = resolve_output_dir(output_dir)
    target = target_dir / ENTRY_FILENAME
    try:
        target_dir.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    except OSError as exc:
        raise OSError(f"failed to write entry file {target}: {exc}") from exc
    return target


def main() -> int:
    """Entry point: write the joke, report errors on stderr."""
    try:
        write_entry()
    except (EntryValidationError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
