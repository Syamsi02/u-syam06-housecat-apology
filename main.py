"""A housecat's one-line apology for knocking coffee onto a keyboard.

Writes the single sentence to /output/entry.txt. Pure standard library.
"""

import os

# One sentence, well inside the 1-200 character gate; the joke lands
# in the last few words, where the keyboard owes the cat an apology.
LINE = (
    "I'm sorry the keyboard was parked in my sunbeam when the coffee "
    "went over \u2014 the cup was yours, the sunbeam was mine, and frankly "
    "the keyboard never once apologized for being so warm."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
