"""The Mosquito That Found You at 3 A.M.: One Line.

Writes one line, spoken by the mosquito, to /output/entry.txt.
The line names the time (3:09 a.m.), the place in the room it
came from (the humidifier mist) and where it bit (the one toe
outside the blanket), in at most 100 characters.
"""

import os

LINE = (
    "3:09 a.m.: I surfed your humidifier mist in and bit "
    "the one toe outside the blanket. Five stars."
)


def check(line: str) -> None:
    """Hold the line to the gate: one line, 1-100 characters."""
    assert 1 <= len(line) <= 100, len(line)
    assert "\n" not in line
    assert "3:09 a.m." in line          # the time
    assert "humidifier" in line         # the place in the room
    assert "toe" in line                # where it bit


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
