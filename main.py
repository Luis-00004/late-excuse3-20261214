"""The Funniest One-Line Late Excuse — one-tab rabbit hole.

The angle: an innocent, practical errand (open one tab to check
directions) quietly escalates into a full research detour, and the
speaker resurfaces not with an apology-shaped excuse but with a
completely useless new expertise — strong opinions on roundabout
design. The joke lands in one clause because the cost (being late)
and the payoff (a passionate stance nobody asked for) are wildly
out of proportion, which is exactly how a browser rabbit hole feels.

This program writes that single sentence to /output/entry.txt.
It takes no arguments (argv is ignored), uses only the standard
library, and is deterministic: every run produces byte-identical
output.
"""

import os
import sys

ENTRY = (
    "Sorry I'm late — I opened one tab for directions "
    "and returned with strong opinions on roundabout design."
)

DEFAULT_OUTPUT_PATH = "/output/entry.txt"


def _validate(text: str) -> str:
    """Return ``text`` if it is a valid entry, else raise ValueError.

    A valid entry is a non-blank string holding exactly one line of
    1-160 characters. Checking the type and blankness explicitly (not
    just the length) means a future edit that accidentally swaps in
    ``None``, bytes, or a whitespace-only placeholder fails loudly
    here instead of writing a useless file.
    """
    if not isinstance(text, str):
        raise ValueError(
            "entry must be a string, got %s" % type(text).__name__
        )
    if not text.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line (no line breaks)")
    if not 1 <= len(text) <= 160:
        raise ValueError(
            "entry must be 1-160 characters, got %d" % len(text)
        )
    return text


def write_entry(output_path: str = DEFAULT_OUTPUT_PATH) -> str:
    """Validate the entry and write it to ``output_path``.

    The entry must be a single line of 1-160 characters. It is
    written as UTF-8 followed by exactly one trailing newline.
    Parent directories are created as needed. Returns the path
    written.
    """
    _validate(ENTRY)

    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)

    payload = (ENTRY + "\n").encode("utf-8")
    with open(output_path, "wb") as handle:
        handle.write(payload)
    return output_path


def main():
    # argv is intentionally ignored: the program is no-arg by design.
    write_entry()
    return 0


if __name__ == "__main__":
    sys.exit(main())
