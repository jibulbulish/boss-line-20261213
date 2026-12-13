# SPDX-License-Identifier: MIT
"""Write the one line to /output/entry.txt (fallback: ./entry.txt).

The unsendable line: an 'optional' meeting, a passive-aggressive
'noted', and optional invites reclassified as jury duty.
"""
import os

LINE = (
    "You marked the meeting 'optional,' then replied 'noted' when I "
    "skipped it — congratulations, every optional invite is now jury "
    "duty with worse coffee."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip()
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE == LINE.strip(), "no leading/trailing whitespace"
    LINE.encode("utf-8")
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
