"""Contest entry for "Your Session Has Expired: The One-Line Version That Hurts".

Exactly one line, at most 199 characters: the session-expired notice,
rewritten as funny and as painful as possible — the autosave was a rumour.
Writes the entry line to /output/entry.txt (UTF-8, newline-terminated).
"""

import os

LINE = "Your session has expired — it waited until the exact second you clicked Submit, because even a timeout likes a dramatic exit."
OUTPUT_PATH = "/output/entry.txt"

# Contest rule: exactly one line, at most 199 characters.
assert len(LINE) <= 199, f"entry is {len(LINE)} characters, limit is 199"


def write_entry(path, text):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
