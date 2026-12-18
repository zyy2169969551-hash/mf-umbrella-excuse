"""The Funniest One-Line Excuse Your Umbrella Could Give — entry for make.fun.

Writes the entry to output/entry.txt and prints it.
"""

import os

ENTRY = (
    "My umbrella's excuse: \"I didn't bail during the storm—I was demonstrating "
    "exactly how much you needed me.\""
)


def main() -> None:
    os.makedirs("output", exist_ok=True)
    with open("output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
