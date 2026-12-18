"""One Line: The Fridge at Midnight (one sentence, max 280 characters).

The funniest line about opening the fridge at midnight, written to
/output/entry.txt.
"""

import os

LINE = (
    "Opening the fridge at midnight, I stared at the leftovers like "
    "they owed me money, and the leftovers stared back like they'd "
    "already spent it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
