#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line — entry writer.

Writes the chosen one-line resignation letter (spoken by the alarm clock
itself) to /output/entry.txt. Python standard library only, deterministic.
"""

import os

ENTRY = "I resign, effective immediately, after 2,190 mornings of being smashed for telling the truth on time. I leave my bell, my dignity and one last alarm \u2014 set for never \u2014 to my successor, the sun."


def validate_round_trip(out_path: str) -> str:
    """Read back the written file and check the gate: 1-199 chars,
    a single line, and not only whitespace. Returns the text."""
    with open(out_path, "r", encoding="utf-8") as f:
        text = f.read()
    assert text.strip(), "entry is empty or whitespace-only"
    assert "\n" not in text.strip(), "entry must be a single line"
    assert len(text) <= 199, f"entry is {len(text)} chars, over the 199 cap"
    return text


def main() -> None:
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    text = validate_round_trip(out_path)
    print(f"OK: {len(text)} chars: {text}")


if __name__ == "__main__":
    main()
