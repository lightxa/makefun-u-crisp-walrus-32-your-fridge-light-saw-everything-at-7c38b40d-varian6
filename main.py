"""Fridge-light witness line, written to the harness output file."""

import os

ENTRY = (
    "3 a.m. I lit you gnawing the last cold chicken thigh, "
    "mumbling 'just the crispy skin'; at breakfast you'll blame "
    "the dog, who won't step on the kitchen tiles."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        target = os.path.join("output", "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
