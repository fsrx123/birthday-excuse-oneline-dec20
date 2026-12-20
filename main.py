"""Entry for the funniest one-line excuse for forgetting a birthday.

Writes exactly one line (well under the 200-character limit) to
/output/entry.txt, falling back to ./entry.txt when /output is unavailable.
"""

import os

LINE = (
    "I wrote your birthday in my diary under your nickname, then spent "
    "the whole day wondering who Captain Biscuit was and why he deserved a cake."
)


assert len(LINE) <= 200 and "\n" not in LINE


def write_entry(path):
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        write_entry("/output/entry.txt")
    except OSError:
        write_entry("./entry.txt")


if __name__ == "__main__":
    main()
