import os

LINE = (
    "2 AM, door opening #4: barefoot in my cold glow, you've "
    "checked the same 3 shelves, "
    "moved the ketchup twice, and the cheesecake still isn't "
    "going to apologize first."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
