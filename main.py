"""Write the late-to-work excuse to the entry file."""

import os

LINE = (
    "Sorry — my alarm and I had a stand-up meeting, "
    "and it kept snoozing every action item."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
