"""Typing Dots - make.fun entry."""

import os

ENTRY = "Those dots vanished right as my coffee went cold — even my reply needed a dramatic exit."


# Length check: one-liner stays under 140 characters.
assert len(ENTRY) < 140


def main():
    print(ENTRY)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
