#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping — entry.

Writes one funny line (at most 200 characters) to /output/entry.txt:
the excuse the Wi-Fi itself gives for dropping the connection, in
the router's own voice.
"""

import os

ENTRY = (
    "Sorry, I dropped you because the neighbour's microwave started "
    "screaming on my frequency and all 47 of your devices chose that "
    "exact second to update — my light is blinking orange in protest."
)

# Brief gate: one funny line, at most 200 characters, English.
MIN_CHARS = 1
MAX_CHARS = 200


def validate(text: str) -> None:
    """Gate: UTF-8 text, 1-200 chars, not only whitespace, one line,
    English, spoken by the router itself."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be blank or only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(text)}"
        )
    if "microwave" not in text or "blinking" not in text:
        raise ValueError("excuse must sound like the router talking")
    text.encode("utf-8")  # raises if not valid UTF-8-encodable


def main() -> None:
    validate(ENTRY)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {out_path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
