"""Battery excuse entry.

Writes the battery's one-line excuse for dying at 12 percent
to /output/entry.txt.
"""

from pathlib import Path

LIMIT = 160
OUTPUT = Path("/output/entry.txt")

excuse = (
    "I quit at 12% after ten minutes as your flashlight, "
    "hunting the charger tangled under your pillow."
)


def check(text):
    if not text.strip():
        raise ValueError("empty entry")
    if "\n" in text or "\r" in text:
        raise ValueError("entry has to stay on one line")
    if text != text.strip() or "  " in text or "\t" in text:
        raise ValueError("stray spaces in entry")
    if "12%" not in text:
        raise ValueError("the excuse has to mention 12%")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit is {LIMIT}")
    return text


def main():
    line = check(excuse)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(line, encoding="utf-8")
    OUTPUT.chmod(0o644)


if __name__ == "__main__":
    main()
