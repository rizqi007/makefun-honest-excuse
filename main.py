"""Print one honest excuse for missing a deadline."""


def excuse() -> str:
    return (
        "Sorry, boss — I missed the deadline because I treated Friday "
        "like a buffer and Monday like a surprise, which is exactly "
        "the time-management system I'm asking you not to audit."
    )


def main() -> None:
    print(excuse())


if __name__ == "__main__":
    main()
