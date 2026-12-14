import os

LINE = "At 9:47pm, Nia asked AI to get Leo to bed in 10 minutes; Leo negotiated 2 stories, so she read to both kids: Leo and the speaker."


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
