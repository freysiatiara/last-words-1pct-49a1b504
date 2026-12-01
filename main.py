"""Last words of a phone at 1% battery.

Writes a single line to /output/entry.txt.
Standard library only. No network, no reads outside this repo.
"""

import os

LINE = (
    "1%. I'm spending my last electron to autocorrect 'duck' back to "
    "the word you actually meant. You're welcome."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
