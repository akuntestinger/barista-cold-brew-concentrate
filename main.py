"""Write one cold brew concentrate recipe to /output/entry.txt."""

import os

RECIPE = (
    "100g coarse coffee (sea-salt size) + 600g cold water in jar. "
    "Stir 10 sec, cover, fridge 16h. "
    "Paper-filter, never squeeze (bitter!). "
    "Dilute 1 part concentrate : 2 parts cold water."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 180, len(RECIPE)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
