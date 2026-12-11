"""Entry for "Restart Required to Update: The Honest One-Line Popup".

Writes one brutally honest restart popup line to $MAKEFUN_OUTPUT_DIR/entry.txt.
The gate requires 1-199 UTF-8 characters, not only whitespace, so the
program refuses to write a line that would fail it.
"""

import os

LINE = (
    "Restart required to install updates. Your 40 unsaved tabs, the report due "
    "in 47 minutes, and the sentence you just typed are about to die. "
    "[Restart now] [Snooze - it restarts at 3 a.m. anyway]"
)


def main() -> None:
    if not 1 <= len(LINE) <= 199 or not LINE.strip():
        raise ValueError(f"entry line is {len(LINE)} chars, must be 1-199")
    try:
        out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    except KeyError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
