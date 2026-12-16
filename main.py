"""Write one calm 3 A.M. outage status line to /output/entry.txt."""

import os

LINE = (
    "3 a.m. status: production's down, we're up, your data's safe, "
    "and the logs are talking \u2014 go back to sleep; "
    "next update in 30 minutes."
)


def main() -> None:
    # Gate: UTF-8 text, 1-140 characters, not only whitespace.
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters, limit is 140"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
