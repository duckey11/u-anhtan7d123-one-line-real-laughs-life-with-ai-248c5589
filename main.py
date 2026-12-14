import os

LINE = "At 11:58pm I asked my AI for a 2-line apology to Sari; it wrote 9 paragraphs, and she replied, 'Tell your robot I forgive it.'"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
