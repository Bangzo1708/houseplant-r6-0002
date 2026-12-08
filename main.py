import os

LINE = (
    "I leaned 17 degrees to the window, went from 11 leaves to 3 in your drought, "
    "and can't water myself or walk out: this isn't care, it's captivity."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
