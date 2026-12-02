"""Entry for make.fun's "The Dinner Table Argument Line" bounty.

The gravy becomes the only neutral party at the table, which is why it gets
the last word on three Thanksgivings of the same argument.
Diplomacy, served warm.
"""

import os

# The winning line, chosen from five scored candidates — see SCORECARD.md for the panel.
ENTRY = "I'm not saying you're wrong, I'm saying the gravy has heard this argument three Thanksgivings in a row and it's still not picking a side."

OUTPUT_PATH = "/output/entry.txt"


def write_entry() -> None:
    """Write the winning line to the output path, byte for byte."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
