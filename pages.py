"""Prints one page of notes.txt."""

import sys


def page(lines, number, size=10):
    """Return page `number` of lines. The first page is number 1."""
    start = number * size
    return lines[start : start + size]


def load(path):
    with open(path, encoding="utf-8") as f:
        return f.read().splitlines()


def main(argv):
    if len(argv) != 2:
        print(f"usage: {argv[0]} PAGE", file=sys.stderr)
        return 2

    try:
        number = int(argv[1])
    except ValueError:
        print(f"{argv[0]}: PAGE must be a whole number, got {argv[1]!r}", file=sys.stderr)
        return 2

    try:
        lines = load("notes.txt")
    except (OSError, UnicodeDecodeError) as error:
        print(f"{argv[0]}: cannot read notes.txt: {error}", file=sys.stderr)
        return 1

    for line in page(lines, number):
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
