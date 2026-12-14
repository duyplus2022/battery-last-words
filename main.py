import os

ENTRY = "I spent four hours lighting your pocket while you told everyone I was dying for no reason."

MAX_WORDS = 25
MAX_CHARS = 200
OUTPUT_FILENAME = "entry.txt"


def validate_entry(text):
    assert "\n" not in text, "Entry must be a single line."
    assert len(text.split()) <= MAX_WORDS, "Entry exceeds the 25-word limit."
    assert len(text) <= MAX_CHARS, "Entry exceeds the 200-character limit."


def main():
    validate_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
