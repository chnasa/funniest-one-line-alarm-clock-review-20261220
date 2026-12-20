"""One-line alarm clock review: writes the entry text to /output/entry.txt."""

import os

LINE = (
    "★★★★★ My alarm clock has two settings: red-eyed surveillance all "
    "night, 6:30 air raid — snooze is the peace treaty I violate daily."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
