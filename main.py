import os

LINE = (
    "My AI coworker joins every meeting, records every word, "
    "then asks, 'Sorry, what did I miss?'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
