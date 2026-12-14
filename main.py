import os

LINE = (
    "You have opened me 4 times since 3 a.m. The rice has not changed, "
    "the cake is gone, and for the record, I saw nothing."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
