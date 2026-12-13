#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending.

A tired wallet rates its owner's spending in one line: a forgotten
Headspace subscription on one side, 2 a.m. panic checkouts on the
other, and the wallet funding both. One star, no refill in sight.
"""

import os

ENTRY = (
    "★☆☆☆☆ $14.99/mo for Headspace since March, opened twice; "
    "at 2 a.m. he buys calm by app, panic by checkout. I fund both."
)


def output_path():
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 199, len(text)
    with open(output_path(), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
