"""Write one out-of-office reply for New Year's Day to /output/entry.txt."""

import os

LINE = (
    "Even my auto-reply asked for New Year's Day off, so I am covering "
    "for it to say I am out of office and will answer tomorrow."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
