import os

LINE = (
    "I'm sorry: I was so sure I'd fixed it that I wrote the victory note first "
    "— the bug is fine, it's everything around it that's broken now."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
