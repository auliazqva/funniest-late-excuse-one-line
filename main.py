"""One Line: The Funniest Excuse for Being Late.

Writes a single deadpan excuse to /output/entry.txt, per the bounty gate:
UTF-8 text of 1 to 200 characters, one line, no explanation.
"""

import os

LINE = (
    "Sorry, I spent ten minutes apologizing to a mannequin "
    "for stepping on its foot."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert "\n" not in LINE, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
