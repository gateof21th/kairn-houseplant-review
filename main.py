#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You — make.fun entry.

Writes one line to /output/entry.txt: the performance review a
houseplant would give its caretaker, in the plant's own voice.
The gate is UTF-8 text of 1 to 199 characters, not only whitespace.
"""

from pathlib import Path

# Final: trimmed to fit the 199 cap — the saucer alone implies the
# days. Verdict lands on the lean: toward the light, never toward him.
LINE = (
    "He waters me in guilty floods, then droughts; my roots sit in the "
    "saucer. He turns my thin side to the guests and calls my survival "
    "'low maintenance.' I lean toward the window. Never toward him."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 199, f"line is {len(text)} chars, gate is 1-199"
    assert "\n" not in text, "entry must be a single line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars")


if __name__ == "__main__":
    main()
