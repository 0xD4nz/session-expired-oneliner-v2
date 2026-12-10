#!/usr/bin/env python3
"""One-line entry for the 'Your session has expired' bounty.

The dreaded session-timeout notice, condensed into a single painful
sentence, and written out to /output/entry.txt for the judges.
"""

import os
import sys

OUT_PATH = "/output/entry.txt"
MAX_CHARS = 199

# The entry's three beats, joined with single spaces: the setup, the loss,
# and the twist. Keep these exact — the bounty judges the one-liner, not us.
BEATS = (
    "Your session expired at 2:47 a.m. on page 4 of 5, after 14 minutes of staring at it.",
    "Your 47-minute form, 3 unsaved drafts and 1,204-word reply are gone.",
    "Please log in again to lose them properly.",
)


def build_entry() -> str:
    """Assemble the entry sentence from its three beats."""
    return " ".join(BEATS)


def validate(text: str) -> None:
    """Fail loudly if the entry breaks the one-line / length gate.

    A single line means no line breaks of either flavour and no
    surrounding whitespace — any of those would change what the
    judges read. Length is counted in characters, as the bounty does.
    """
    if not text.strip():
        sys.exit("entry must not be empty or whitespace only")
    if text != text.strip():
        sys.exit("entry must not start or end with whitespace")
    if "\n" in text or "\r" in text:
        sys.exit("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        sys.exit(f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}")


def write_entry(text: str) -> None:
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    os.chmod(OUT_PATH, 0o644)


def verify(text: str) -> None:
    """Read the file back and make sure it is exactly what we intended.

    Checks both the text and the byte count: the file must be the entry
    plus one trailing newline, nothing more, so a stray extra newline or
    a wrong encoding cannot slip through silently.
    """
    expected = text + "\n"
    with open(OUT_PATH, encoding="utf-8") as handle:
        on_disk = handle.read()
    if on_disk != expected:
        sys.exit("written file does not match the entry text")
    if os.path.getsize(OUT_PATH) != len(expected.encode("utf-8")):
        sys.exit("written file has an unexpected byte size")


def main() -> None:
    entry = build_entry()
    validate(entry)
    write_entry(entry)
    verify(entry)
    print(entry)


if __name__ == "__main__":
    main()
