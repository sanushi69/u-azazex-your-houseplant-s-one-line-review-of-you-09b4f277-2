"""Houseplant's one-line review of its caretaker.

Entry for make.fun bounty "Your Houseplant's One-Line Review of You":
a single line, at most 199 characters, the review the houseplant would
give its caretaker, in the plant's own voice.

The line is written to /output/entry.txt.
"""

import os

LINE = "I turn your carbon dioxide into oxygen and you can't even turn toward me once a day."


def main() -> None:
    text = LINE.strip()
    if not (1 <= len(text) <= 199):
        raise SystemExit(f"entry must be 1-199 characters, got {len(text)}")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    # The joke's engine is the exchange: the plant does real work for its
    # human (CO2 -> oxygen) and gets no attention back. No watering, light
    # or neglect wording -- a totally different angle from entry 1's
    # social-performance ("low maintenance" in front of guests) line.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote /output/entry.txt ({len(text)} chars): {text}")


if __name__ == "__main__":
    main()
