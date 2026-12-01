"""Placard from 3026: Explain a 2026 Household Object to Future Archaeologists.

Writes one single-sentence museum wall card to /output/entry.txt:
a year-3026 curatorial label for the 2026 kitchen junk drawer.
Stdlib only. Respects MAKEFUN_OUTPUT_DIR. Writes with open("wb")
plus chmod 0644, no tempfile, never removes /output.
"""

import os

OBJECT_LABEL = "Junk Drawer, 2026"

CONTENTS = [
    "forty-one batteries of unknown charge",
    "six keys to no known lock",
    "one chopstick",
    "the manual for an appliance the household no longer owned",
]

HABIT = "opened several times a day and sorted never"


def build_entry():
    """Compose the wall card from its labelled parts, one sentence."""
    listed = ", ".join(CONTENTS[:-1]) + ", and " + CONTENTS[-1]
    return "%s: a kitchen drawer containing %s, %s." % (
        OBJECT_LABEL,
        listed,
        HABIT,
    )


ENTRY_TEXT = build_entry()

MAX_CHARS = 280


def validate(text):
    """Gate check: 1-280 chars, UTF-8, non-blank, exactly one sentence."""
    if not text or not text.strip():
        raise SystemExit("entry is empty")
    if len(text) != len(text.strip()):
        raise SystemExit("entry has leading or trailing whitespace")
    if "  " in text:
        raise SystemExit("entry contains a double space")
    if not text.startswith(OBJECT_LABEL + ":"):
        raise SystemExit("entry must open with the object label")
    if len(text) > MAX_CHARS:
        raise SystemExit("entry exceeds 280 characters: %d" % len(text))
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    if text.count(", and ") != 1:
        raise SystemExit("entry lost its final list join")
    text.encode("utf-8")
    return text


def main():
    text = validate(ENTRY_TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(path, 0o644)
    print("wrote %s (%d chars)" % (path, len(text)))


if __name__ == "__main__":
    main()
