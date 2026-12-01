"""Standup Alibi Sprint — one-line excuse for missing the morning standup.

Writes the entry sentence to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Gate: UTF-8 text, 1-180 characters, not only whitespace.
"""

import os
import sys

LINE = (
    "Sorry I missed standup \u2014 I said \u2018snooze\u2019 to my smart speaker "
    "and it took that as a legally binding order to cancel all my meetings until noon."
)


def main() -> int:
    if not 1 <= len(LINE) <= 180:
        print(f"entry must be 1-180 chars, got {len(LINE)}", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("entry must not contain a newline or carriage return", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("entry must not have leading or trailing whitespace", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
