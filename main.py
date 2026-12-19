"""Cat resignation, promotion-humiliation class.

The toddler promoted the vacuum over the cat; probation
is the final sting. One formal line, under the word cap.
"""

import os

LINE = ("I resign: the toddler promoted the vacuum to head "
        "of security, and after nine years I am still "
        "on probation.")


def main() -> None:
    """Write the resignation line without a trailing newline."""
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    assert len(LINE.split()) <= 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
