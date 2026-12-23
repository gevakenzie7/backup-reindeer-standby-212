"""Backup reindeer naming entry for the make.fun one-line bounty.

The name is literal — Standby — and the joke is the counted
history behind it: harnessed, fed, and stood down 212
Christmases in a row, still wearing the bells.
"""

from pathlib import Path

ENTRY = (
    "Santa's backup reindeer is Standby — harnessed, fed, and stood "
    "down 212 Christmases in a row, still wearing the bells."
)
CAP = 160


def validate(entry: str) -> None:
    # Name, counted Christmases, and the bells are the three
    # load-bearing parts; lose one and the line stops working.
    assert "Standby" in entry, "the reindeer must be named"
    assert "212 Christmases" in entry, "the counted history must stay"
    assert entry.endswith("bells."), "sting must land on the last word"


def main() -> None:
    validate(ENTRY)
    assert 1 <= len(ENTRY) <= CAP, f"entry is {len(ENTRY)} chars, cap {CAP}"
    assert "\n" not in ENTRY, "entry must stay one line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)}/{CAP} characters to {out}")


if __name__ == "__main__":
    main()
