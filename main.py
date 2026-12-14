import os

LINE = (
    "After 214 mornings of snooze-punches and one flight into your laundry, "
    "I finally believed you: you don't want waking up, you want an accomplice."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
