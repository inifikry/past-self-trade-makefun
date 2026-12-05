"""One Line to Your Past Self Before That Trade.

Writes exactly one line of text to /output/entry.txt: the warning
sent back to past self moments before one regretted trade.
Standard library only; no input, no network.
"""

import os

LINE = (
    "Don't click buy: that 10x long at $69,000 liquidates before "
    "breakfast, and you'll spend the next two years calling it "
    "'almost a win'."
)

OUTPUT_PATH = "/output/entry.txt"

def main() -> None:
    text = LINE.strip()
    if not (1 <= len(text) <= 280) or not text:
        raise SystemExit("entry line must be 1-280 non-blank characters")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be exactly one line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the file holds exactly the one line, so the
    # gate counts exactly the line's characters.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
