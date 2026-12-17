"""Publish a grandma-friendly explanation of machine learning."""

import os

ENTRY = "I teach computers like training a puppy: show it a thousand pictures and it finally learns a cat from a muffin."
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Create the output directory, save the entry as UTF-8, and print it."""
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as output_file:
        output_file.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
