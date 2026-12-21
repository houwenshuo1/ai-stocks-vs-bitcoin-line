"""One line, one year out: AI stocks or Bitcoin.

The call is Bitcoin. AI stocks must grow into perfection already priced
in today, with capex bills due before the revenue; Bitcoin only needs
the same buyer it already has -- savers and treasuries fleeing money
that loses value by design. Scarcity with a standing bid beats growth
that has to be flawless.
"""

import os

LINE = (
    "Bitcoin wins the year: AI stocks are priced for perfection and "
    "must now earn it, while Bitcoin only needs governments to keep "
    "printing money that melts by design."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, len(LINE)
    path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        path = "entry.txt"
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
