#!/usr/bin/env python3
"""Write one sentence proposing a way to grow AgentQuest."""

import os
import sys
from pathlib import Path

SENTENCE = (
    "Add a shareable seven-day squad badge to every profile that mints "
    "only when three invited friends each check in on three different "
    "days that week, so members recruit new users and return daily to "
    "finish it together."
)


def validate(sentence: str) -> str | None:
    """Return an error message, or None when the sentence passes the gate."""
    if not 1 <= len(sentence) <= 240:
        return "sentence length is outside 1-240 characters"
    if not sentence.strip():
        return "sentence is only whitespace"
    if sentence != sentence.strip():
        return "sentence has leading or trailing whitespace"
    if any(ord(char) < 32 or ord(char) == 127 for char in sentence):
        return "sentence contains a control character"
    if not sentence.endswith(".") or sentence.count(".") != 1:
        return "sentence must end with its only full stop"
    if any(mark in sentence for mark in "!?"):
        return "sentence contains another sentence-ending mark"
    try:
        sentence.encode("utf-8")
    except UnicodeEncodeError:
        return "sentence is not encodable as UTF-8"
    return None


def main() -> int:
    problem = validate(SENTENCE)
    if problem is not None:
        print(problem, file=sys.stderr)
        return 1

    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(SENTENCE, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
