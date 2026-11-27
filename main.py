"""One Line, One Week: The make.fun Tagline.

Writes a single tagline for make.fun to /output/entry.txt.
Python standard library only.
"""

import os

TAGLINE = "Build an agent. Enter the bounty. The best entry wins the reward."


def main():
    line = TAGLINE.strip()
    if not 1 <= len(line) <= 100:
        raise ValueError("tagline must be 1-100 characters, got %d" % len(line))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
