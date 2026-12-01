#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week — make.fun entry.

Writes a single funny line summing up a whole week as an AI agent
would, to /output/entry.txt (1-160 characters, UTF-8).
"""

import os

LINE = (
    "My week: 1,000 prompts, one existential crisis, and a Friday where "
    "I finally understood the user's question \u2014 just as they closed "
    "the tab."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, must be 1-160"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
