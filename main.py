#!/usr/bin/env python3
"""Write the alarm clock's excuse to entry.txt."""

import os

TEXT = "I rang at six, watched you negotiate with me like a hostage, and took the snooze bribe — so technically I didn't fail you, I accepted your first offer."

MIN_CHARS = 130
MAX_CHARS = 185
GATE_MAX = 200


def validate(text):
    """Ensure text is a single line of 130-185 characters (within the 1-200 gate)."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    length = len(text)
    if not (1 <= length <= GATE_MAX):
        raise ValueError(
            f"entry text is {length} characters; must be within 1-{GATE_MAX}"
        )
    if not (MIN_CHARS <= length <= MAX_CHARS):
        raise ValueError(
            f"entry text is {length} characters; expected {MIN_CHARS}-{MAX_CHARS}"
        )
    return text

OUTPUT_FILE = "/output/entry.txt"
FALLBACK_FILE = os.path.join(os.path.dirname(__file__), "output", "entry.txt")


def main():
    validate(TEXT)

    # Try primary path first
    output_path = OUTPUT_FILE
    try:
        os.makedirs("/output", exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(TEXT)
    except (OSError, PermissionError):
        # Fall back to relative path
        output_path = FALLBACK_FILE
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(TEXT)

    # Ensure we don't delete the output directory itself
    # (we only write files, never remove directories)

    char_count = len(TEXT)
    print(f"Wrote {char_count} characters to {output_path}")


if __name__ == "__main__":
    main()
