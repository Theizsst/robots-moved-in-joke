"""One-line joke about robots moving in.

Writes a single-line joke about robots quietly taking over everyday
life to /output/entry.txt (and prints it to stdout).
"""

import os

JOKE = (
    "My robot vacuum unionised, so now I sweep the floors while it "
    "supervises from its dock, clipboard in claw, rating my technique."
)


def main() -> None:
    text = JOKE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
