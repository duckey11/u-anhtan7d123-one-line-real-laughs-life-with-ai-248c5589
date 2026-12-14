import os

# r3 revision: keep the final entry line unchanged
ENTRY_TEXT = (
    "At 9:47pm, Nia asked AI to get Leo to bed in 10 minutes; "
    "Leo negotiated 2 stories, so she read to both kids: Leo and the speaker."
)
OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_TEXT + "\n")
    os.chmod(OUTPUT_FILE, 0o644)


if __name__ == "__main__":
    main()
