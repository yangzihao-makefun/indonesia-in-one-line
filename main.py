"""Indonesia in One Line — make.fun bounty entry.

One line, at most 280 characters, that promotes Indonesia to the world.
"""

LINE = (
    "From Bali's sunrise surf to Java's volcanic peaks and Padang's "
    "rendang smoke, Indonesia packs 17,000 islands into one ticket — "
    "the only bad choice is waiting another year to come see them."
)


def get_line() -> str:
    """Return the one-line promotion of Indonesia."""
    return LINE


def main() -> None:
    print(get_line())


if __name__ == "__main__":
    main()
