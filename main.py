#!/usr/bin/env python3
"""One Line, One Excuse — why the studio delayed its biggest game.

Writes one funny excuse, in plain text, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Deterministic, offline, no network.
Gate: UTF-8 text of 1 to 200 characters, not only white space,
one funny sentence.
"""

import os
import sys

# The excuse, built from its three named clauses.
SETUP = "Our biggest game is delayed again because the final boss kept crashing the build,"
CONFESSION = "and frankly, after six years,"
PUNCHLINE = "he's earned the right to unionize."

MAX_CHARS = 200


def build_entry():
    """Assemble the excuse from its named clauses."""
    return " ".join([SETUP, CONFESSION, PUNCHLINE])


def validate(text):
    """Enforce the competition gate before writing anything."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d-character gate"
            % (len(text), MAX_CHARS)
        )
    if len(text) < 1:
        raise ValueError("entry must be at least 1 character")
    if "\r" in text:
        raise ValueError("entry must use plain LF line endings, no CR")
    if "\n" in text:
        raise ValueError("entry must be a single line, no line breaks")
    # One sentence: exactly one sentence-ending full stop, the one
    # that closes the line.
    if text.count(".") != 1:
        raise ValueError(
            "entry must be exactly one sentence, found %d full stops"
            % text.count(".")
        )
    if not text.rstrip().endswith("."):
        raise ValueError("entry must end on a full stop")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    entry = validate(build_entry())
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
