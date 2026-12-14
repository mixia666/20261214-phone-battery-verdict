"""Write one dying-battery verdict to /output/entry.txt.

One line, at most 25 words and 200 characters, in the voice of a phone
battery on its last 3%. Deterministic, standard library only.
"""

import os

MAX_CHARS = 200
MAX_WORDS = 25

LINE = (
    "3% left. You ignored my 20% warning for two hours of strangers "
    "arguing about soup, then used my flashlight to find the charger "
    "beside you.\n"
)


def validate(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1 to %d characters, got %d" % (MAX_CHARS, len(text)))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text.split()) > MAX_WORDS:
        raise ValueError("entry must be at most %d words" % MAX_WORDS)
    if "\n" in text.rstrip("\n"):
        raise ValueError("entry must be a single line")
    if text.rstrip("\n") != text.rstrip():
        raise ValueError("entry must not have trailing whitespace")
    # The joke is exactly at the 25-word cap: guard it so a future
    # edit cannot quietly push the line over the sponsor's limit.
    if not text.startswith("3% left."):
        raise ValueError("entry must open in the battery's voice")
    text.encode("utf-8")


def main():
    validate(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
