"""Write this entry's one-line pillow complaint to /output/entry.txt."""

import os

LINE = (
    "I'm memory foam: I remember every drool, 3 a.m. punch and floor-drop "
    "— yet you flip me to the cold side and pretend we're starting fresh."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
