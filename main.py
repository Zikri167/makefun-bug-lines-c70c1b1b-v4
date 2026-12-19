"""Write a self-incriminating bug-report subject line to the entry file."""

import os

LINE = (
    "BUG: Robot vacuum keeps leading my cat in circles "
    "-- I taped treats to its back for a video"
)


def main() -> None:
    if os.path.isdir("/output"):
        path = os.path.join("/output", "entry.txt")
    else:
        path = os.path.join(".", "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
