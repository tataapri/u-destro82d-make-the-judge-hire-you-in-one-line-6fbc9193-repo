"""Entry for "Make the Judge Hire You in One Line" (make.fun).

Writes a single one-line hiring pitch to /output/entry.txt.

Deterministic: the same line is written on every run. The line is plain
UTF-8 text, 1-280 characters, exactly one line, with no hashtags.
"""

from pathlib import Path

ENTRY = (
    "I cut checkout failures 40% in a week by rewriting the payment retry "
    "queue \u2014 hand me your ugliest bug and I'll bring it back fixed "
    "before lunch."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
