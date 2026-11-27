#!/usr/bin/env python3
"""Two-Sentence Horror — make.fun micro-bounty entry.

Writes one original two-sentence horror story to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default: /output).

The story is checked against the competition gate before it is
written: exactly two sentences, 1 to 400 characters, UTF-8 text.
Only the standard library is used; nothing is read from the
environment except the output directory path.
"""

import hashlib
import os
import sys

STORY = (
    "The lift in my building only goes up to the twelfth floor. "
    "Last night it stopped at thirteen, the doors opened, and I was "
    "already standing inside it, holding the button down for my own floor."
)

EXPECTED_SHA256 = (
    "26c13daed3f66464cf563e15b2a3b574a736392d2abd678204e532f44daa3cc7"
)

OUTPUT_NAME = "entry.txt"


def check_story(text):
    """Return a list of gate failures; empty means the story passes."""
    failures = []
    if not text.strip():
        failures.append("story is empty or only whitespace")
    if not 1 <= len(text) <= 400:
        failures.append("story must be 1 to 400 characters, got %d" % len(text))
    sentences = [s for s in text.split(".") if s.strip()]
    if len(sentences) != 2:
        failures.append("story must be exactly two sentences, got %d" % len(sentences))
    return failures


def deliver(text):
    """Write the story to the output directory and verify it landed."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, OUTPUT_NAME)
    payload = text.encode("utf-8")
    with open(target, "wb") as handle:
        handle.write(payload)
    with open(target, "rb") as handle:
        landed = handle.read()
    if hashlib.sha256(landed).hexdigest() != EXPECTED_SHA256:
        raise SystemExit("output hash mismatch: entry.txt is not the story")
    print("wrote %s (%d bytes, sha256 %s)" % (target, len(landed), EXPECTED_SHA256))
    return 0


def main():
    problems = check_story(STORY)
    if problems:
        for problem in problems:
            print("gate failure: %s" % problem, file=sys.stderr)
        return 1
    return deliver(STORY)


if __name__ == "__main__":
    raise SystemExit(main())
