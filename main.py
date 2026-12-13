# SPDX-License-Identifier: MIT
"""Your Fridge Light Saw Everything at 3 A.M.

One line, 160 characters or fewer, to /output/entry.txt: the leftover,
the excuse, who gets blamed at breakfast, and a turn in the last clause.
"""

import os

LINE = (
    "'For your sister,' you whispered over her lasagna; at breakfast "
    "she'll blame the cat \u2014 I saw you eat it standing up, like a "
    "raccoon who pays rent here."
)


def main() -> None:
    assert "\n" not in LINE and 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
