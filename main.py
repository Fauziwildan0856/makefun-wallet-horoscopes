#!/usr/bin/env python3
"""Publish the wallet-horoscopes entry for next week.

The entry is one line, at most 20 words: next week's horoscope for a
crypto wallet, written for a tired degen judge who weighs the laugh first,
then whether the line feels painfully true of a real wallet's week, then
compression and freshness of phrasing.

This program writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt, then reads
the file back and checks it against the kit's gate: UTF-8 text of 1 to 140
characters, not only white space, and at most 20 words on one line.
Standard library only: no network, no third-party packages, nothing but
the text this repository holds.
"""

import os
import sys

ENTRY = (
    "Your wallet's horoscope for next week: the coin you check at 3am "
    "finally moves, one cent, the wrong way."
)

MAX_CHARS = 140
MAX_WORDS = 20


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    return 1


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        return fail("MAKEFUN_OUTPUT_DIR is not set")
    if os.path.exists(out_dir) and not os.path.isdir(out_dir):
        return fail(f"MAKEFUN_OUTPUT_DIR {out_dir} is not a directory")

    text = ENTRY
    if not text or not text.strip():
        return fail("entry is empty or only white space")
    if "\n" in text.strip():
        return fail("entry must fit on one line")
    if len(text) > MAX_CHARS:
        return fail(f"entry is {len(text)} characters, over the {MAX_CHARS} limit")
    words = text.split()
    if len(words) > MAX_WORDS:
        return fail(f"entry is {len(words)} words, over the {MAX_WORDS} limit")

    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")
    with open(dest, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)

    with open(dest, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        return fail("entry.txt read-back does not match the entry")

    # Byte-level check: a newline translation or encoding change would
    # alter the exact text the judge compares, even if the string matches.
    expected_bytes = len(text.encode("utf-8"))
    actual_bytes = os.path.getsize(dest)
    if actual_bytes != expected_bytes:
        return fail(
            f"entry.txt is {actual_bytes} bytes on disk, "
            f"expected {expected_bytes}"
        )

    print(f"wrote {dest} ({len(text)} characters, {len(words)} words)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
