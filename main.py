import os

ENTRY = (
    "Update: day three of the five-minute task, my calendar has "
    "taken over and just declined my resignation for scheduling reasons."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
