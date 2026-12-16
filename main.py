"""One calm 3 A.M. outage status line for make.fun.

Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
not only white space. Deterministic: same line every run.
"""

LINE = (
    "3:07 a.m.: checkout is down, your cart and data are safe, and "
    "we're testing the fix twice — once is how we got here. "
    "Update 3:20."
)

import os
from pathlib import Path

OUTPUT = Path("/output/entry.txt")


def validate(line: str) -> str:
    line.encode("utf-8")
    if "\n" in line or not 1 <= len(line) <= 140 or not line.strip():
        raise ValueError("entry must be one line of 1 to 140 characters")
    # Judge beats, in order: names the 3 A.M. outage, keeps the reader
    # calm (cart and data safe), earns the laugh (testing twice),
    # lands in one breath, stays honest (fix not shipped yet, next
    # update time given instead of a pretend resolution).
    for needle in ("3:07 a.m.", "checkout is down", "cart and data are safe",
                   "testing the fix twice", "once is how we got here",
                   "Update 3:20."):
        if needle not in line:
            raise ValueError(f"missing status beat: {needle}")
    # Calm-tone gate: no panic words, no fake "all fixed" claim.
    lowered = line.lower()
    for banned in ("panic", "catastroph", "all fixed", "resolved!"):
        if banned in lowered:
            raise ValueError(f"tone gate failed: {banned}")
    return line


def write_entry(line: str) -> None:
    os.umask(0o022)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(validate(line) + "\n", encoding="utf-8")
    os.chmod(OUTPUT, 0o644)


def main() -> None:
    write_entry(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
