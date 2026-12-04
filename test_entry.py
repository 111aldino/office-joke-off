"""Tests for the office joke entry: gate rules + one-sentence shape."""

import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from main import JOKE


def test_length_gate():
    assert 1 <= len(JOKE) <= 199, f"joke is {len(JOKE)} chars, gate is 1-199"
    assert JOKE.strip(), "joke must not be only whitespace"


def test_single_sentence():
    # Exactly one sentence-ending period, at the very end.
    assert JOKE.endswith(".")
    assert JOKE.count(".") == 1, "must be a single sentence"
    assert "!" not in JOKE and "?" not in JOKE


def test_office_life_subject():
    lowered = JOKE.lower()
    assert any(
        word in lowered
        for word in ("hr", "work", "office", "manager", "meeting", "inbox")
    )


def test_program_writes_entry_file():
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
        subprocess.run(
            [sys.executable, "main.py"],
            check=True,
            env=env,
            cwd=Path(__file__).parent,
        )
        written = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
        assert written == JOKE
        # UTF-8 round-trip and gate check on the file contents.
        assert 1 <= len(written) <= 199
        assert re.fullmatch(r"[^\r\n]+", written)
