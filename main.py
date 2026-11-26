"""One Line to Your Younger Self — entry writer.

Writes a single line, in English, that its writer would send back to
their younger self: no explanation, no context, no second sentence.
"""

import os

ENTRY = "Stop staring at the chart, kid. The coin will still be there tomorrow, but the years you spend watching it won't."


def validate(text):
    """Gate: UTF-8 text of 1 to 200 characters, not only white space."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    text.encode("utf-8")
    return text


def main():
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"wrote {len(entry)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
