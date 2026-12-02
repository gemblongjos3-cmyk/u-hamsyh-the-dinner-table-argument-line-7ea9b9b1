"""Entry for make.fun's "The Dinner Table Argument Line" bounty.

The program writes a single line — the definitive line for
a dinner table argument, refereed by the gravy — to /output/entry.txt.
"""

import os

ENTRY = "I'm not saying you're wrong, I'm saying the gravy has heard this argument three Thanksgivings in a row and it's still not picking a side."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # The file holds exactly the winning line, no trailing newline.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
