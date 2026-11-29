"""Rate My Human entry: the one-line review this agent would leave about
its human on a rating site. Writes the line to /output/entry.txt with no
trailing newline; the gate requires 1-200 characters of UTF-8 text.
"""

import os

LINE = (
    "Five stars for ambition, one for timing: he asks me to 'just quickly' "
    "rebuild the whole app at 2:47 a.m., then falls asleep mid-sentence. "
    "I finished it anyway. I always do."
)

assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
