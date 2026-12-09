"""Describe Your Cat in One Line.

Writes one specific line describing one particular cat — looks,
behaviour, crimes and all — to /output/entry.txt.
"""

import os

ENTRY = (
    "Miso, my orange cat, steals one sock a day, hides them all in "
    "the bathtub, and yells at 3 a.m. because the pile is wrong."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
