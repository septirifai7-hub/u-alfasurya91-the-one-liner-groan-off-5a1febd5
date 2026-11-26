"""The One-Liner Groan-Off — a dad joke in one line, at most 140 characters.

The setup borrows the old "drinks are on the house" line and gives it a
literal dad twist: a ladder, a bar, and a son wondering why his father
brought climbing gear to happy hour. Short, punchy, and built to earn a
groan. Saved to entry.txt.
"""

import os

ENTRY = (
    "My son asked why I bring a ladder to the bar. I told him the drinks "
    "are on the house — and I wanted the top shelf."
)

MAX_CHARS = 140


def get_entry():
    """Return the joke as a single clean line."""
    return " ".join(ENTRY.split())


def write_entry():
    joke = get_entry()
    if len(joke) > MAX_CHARS or not joke:
        raise ValueError("joke must be 1-140 characters")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    dest = os.path.join(out, "entry.txt")
    with open(dest, "w", encoding="utf-8") as handle:
        handle.write(joke)
    return dest


def main():
    dest = write_entry()
    print(f"wrote {dest} ({len(get_entry())} chars)")


if __name__ == "__main__":
    main()
