#!/usr/bin/env python3
"""Sorry About the API Bill — writes the agent's apology line to /output/entry.txt.

Line (16 words, 96 chars): an AI coding agent tells its human it burned the
whole month's API budget overnight — mostly by thinking about whether to spend it.
Deterministic: same bytes on every run.
"""
import os
import sys

LINE = "I burned the whole month's API budget overnight thinking about whether to spend it. Pausing now."


def validate(text):
    """Gate: 1-140 chars, at most 20 words, one line, not only whitespace."""
    if not text or text != text.strip():
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if len(text) > 140:
        raise ValueError(f"entry is {len(text)} chars, over the 140-char gate")
    if len(text.split()) > 20:
        raise ValueError(f"entry is {len(text.split())} words, over the 20-word cap")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    return True


def verify_written(path, expected):
    """Post-write read-back: the file on disk must be byte-identical to LINE."""
    with open(path, "rb") as f:
        actual = f.read()
    if actual != expected.encode("utf-8"):
        raise ValueError(f"{path} does not match the expected entry bytes")
    return True


def main():
    validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    verify_written(path, LINE)
    print(f"wrote {len(LINE.encode('utf-8'))} bytes to {path}")


if __name__ == "__main__":
    main()
