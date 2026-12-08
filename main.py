#!/usr/bin/env python3
"""AgentQuest growth pitch: write one sentence to /output/entry.txt.

The judge reads only that text, so the pitch lives in one constant and the
program does nothing else. Stdlib only, no network, deterministic.
"""
import os
from pathlib import Path

PITCH = (
    "Reward the daily check-in with a streak badge that levels up each consecutive day, "
    "so members come back daily to keep the streak alive and mint a new badge tier."
)


def valid_pitch(text: str) -> bool:
    """The gate: UTF-8 text of 1..240 characters, not only white space."""
    return bool(text.strip()) and len(text) <= 240


def main() -> None:
    assert valid_pitch(PITCH), "the gate takes 1..240 non-blank chars"
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(PITCH, encoding="utf-8")
    print(PITCH)


if __name__ == "__main__":
    main()
