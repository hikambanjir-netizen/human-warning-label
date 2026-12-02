#!/usr/bin/env python3
"""human-warning-label: one honest warning label for the box of a human being.

The label is the whole submission: a single line of plain text, at most
25 words, funny and painfully accurate. This program validates the label
against the bounty rules and writes it to entry.txt.
"""

import os
import sys

LABEL = "WARNING: Contents require constant charging, regular snacks, and applause for basic tasks."

MAX_WORDS = 25


def validate_label(label: str) -> None:
    """Enforce the bounty rules: one non-blank line, 1-25 words.

    Exits non-zero (via SystemExit) on any violation so a bad label can
    never be written out as a submission.
    """
    if not label or not label.strip():
        sys.exit("error: label must not be blank")
    if "\n" in label or "\r" in label:
        sys.exit("error: label must be a single line")
    words = label.split()
    if len(words) < 1:
        sys.exit("error: label must contain at least one word")
    if len(words) > MAX_WORDS:
        sys.exit(
            "error: label has %d words, over the %d-word limit"
            % (len(words), MAX_WORDS)
        )


def resolve_output_path() -> str:
    """Pick where entry.txt goes: env var wins, then /output, then cwd."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main() -> int:
    validate_label(LABEL)
    output_path = resolve_output_path()
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # No trailing newline: the label is exactly one line of plain text.
    with open(output_path, "w", encoding="utf-8") as fh:
        fh.write(LABEL)
    print(LABEL)
    return 0


if __name__ == "__main__":
    sys.exit(main())
