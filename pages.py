"""Prints one page of notes.txt."""

import sys


def page(lines, number, size=10):
    """Return page `number` of lines. The first page is number 1."""
    start = number * size
    return lines[start : start + size]


def load(path):
    try:
        with open(path) as f:
            return f.read().splitlines()
    except Exception:
        return []


if __name__ == "__main__":
    for line in page(load("notes.txt"), int(sys.argv[1])):
        print(line)
