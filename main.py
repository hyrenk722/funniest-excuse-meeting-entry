#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting.

Competition: u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163
Writes one funny single-line excuse for skipping a pointless meeting
to /output/entry.txt (UTF-8, 1-200 characters, not only whitespace).
"""

import os
import sys

EXCUSE = (
    "Skipping \u2014 the agenda says 'discuss next steps' and I've already "
    "taken them all: step one was not joining."
)


def check_gate(text):
    """Return True only if the text satisfies the competition gate."""
    if not isinstance(text, str):
        return False
    if len(text) < 1 or len(text) > 200:
        return False
    if not text.strip():
        return False
    return True


def main():
    if not check_gate(EXCUSE):
        print("gate failed", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != EXCUSE.encode("utf-8"):
        print("output mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
