#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story.

Writes one original horror story for developers (one sentence,
200 characters or fewer) to /output/entry.txt.
"""

STORY = (
    "I typed rm -rf in the wrong terminal and watched the production "
    "database delete itself one file at a time, too slowly to stop "
    "and too fast to save."
)

def main() -> None:
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)

if __name__ == "__main__":
    main()
