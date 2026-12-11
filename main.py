"""Your Session Has Expired: The One-Line Version That Hurts.

Writes one line (1-199 chars) to /output/entry.txt: the expired-session
notice, rewritten to hurt funny.
"""

import os

LINE = (
    "Your session has expired. Please log in again to pick up right where "
    "you left off \u2014 if you can remember where that was, because we "
    "certainly don't."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 199, f"line is {len(text)} chars"
    assert "\n" not in text, "must be a single line"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars")


if __name__ == "__main__":
    main()
