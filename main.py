import os

ENTRY = (
    "Sorry, boss: my alarm rang at 7, I asked for five more minutes, "
    "and my brain converted them into dog years."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
