"""One-Sentence Moon Restaurant Review.

Writes a single-sentence review of the Moon as a restaurant to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).
Pure standard library, deterministic: the same bytes every run.
"""

import os
import sys

REVIEW = (
    "Three stars for the Moon: Earth hangs in the window like a blue plate, "
    "the dust-crusted lamb is superb, but the room has, literally, no "
    "atmosphere, the wine list is wasted on a helmet, and the bill is priced "
    "by the gram, so order the lamb."
)

_TERMINATORS = ".!?"


def _is_single_sentence(text):
    """True when text holds exactly one sentence ending in a full stop."""
    stripped = text.strip()
    if not stripped:
        return False
    if stripped[-1] != ".":
        return False
    return sum(1 for ch in stripped if ch in _TERMINATORS) == 1


def _check_gate(text):
    """Raise SystemExit unless the review passes the competition gate."""
    if not text or text.isspace():
        sys.exit("entry is empty or only whitespace")
    if not 1 <= len(text) <= 240:
        sys.exit("entry is %d characters, outside the 1-240 gate" % len(text))
    if not _is_single_sentence(text):
        sys.exit("entry is not exactly one sentence")
    return text


def _destination():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def main():
    line = _check_gate(REVIEW)
    path = _destination()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(line.encode("utf-8"))
    print("wrote %d characters to %s" % (len(line), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
