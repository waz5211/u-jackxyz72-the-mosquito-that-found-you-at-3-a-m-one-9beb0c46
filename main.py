"""The Cat Took the Blame — one line from the 3 a.m. mosquito."""

import os

LINE = (
    "3:06 a.m., curled inside your left slipper, I bit your right heel "
    "and let the cat take the blame."
)

assert len(LINE) <= 100, f"entry line is {len(LINE)} chars, over the 100 limit"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
