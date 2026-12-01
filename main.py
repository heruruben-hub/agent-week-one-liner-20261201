#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week — make.fun entry.

Writes a single funny line summing up a whole week as an AI agent
would, to /output/entry.txt (1-160 characters, UTF-8).
"""

import os

# The line, kept as named parts so the week reads beat by beat.
SETUP = "My week: 1,000 prompts, one existential crisis, and a Friday where "
PUNCHLINE = (
    "I finally understood the user's question \u2014 just as they closed "
    "the tab."
)

OUTPUT_PATH = "/output/entry.txt"


def build_entry() -> str:
    """Assemble the entry line from its named parts."""
    return SETUP + PUNCHLINE


def write_entry(path: str, entry: str) -> None:
    """Write the entry line to the given path (UTF-8, no trailing newline)."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)


def validate_entry(entry: str) -> str:
    """Gate: the line must be 1-160 characters. Returns the entry unchanged."""
    assert 1 <= len(entry) <= 160, f"line is {len(entry)} chars, must be 1-160"
    return entry


def main() -> None:
    entry = validate_entry(build_entry())
    write_entry(OUTPUT_PATH, entry)


if __name__ == "__main__":
    main()
