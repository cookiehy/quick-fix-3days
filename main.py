"""Write the entry line for the quick-fix bounty."""

import os

ENTRY_LINE = (
    "Status: quick fix shipped! The 10-minute patch only needed a "
    "three-day rewrite of 41 files, and great news — the button is "
    "now exactly the same color it was on Monday."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE)


if __name__ == "__main__":
    main()
