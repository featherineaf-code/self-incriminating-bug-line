"""Print one self-incriminating bug-report subject line."""

import os

LINE = (
    "BUG: Smart lock won't let me in since I set the code "
    "to my wedding anniversary, which I also forgot"
)
MAX_CHARS = 200


def validate(line):
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be blank")
    if len(line) > MAX_CHARS:
        raise ValueError("line is over the character limit")
    return line


def main():
    line = validate(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line)
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    main()
