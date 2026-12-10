"""Write a one-line standup status to /output/entry.txt.

The entry answers the brief in the three classic standup beats --
Shipped, Working on, and Blocked -- within the 160-character gate.
The joke is the lost-in-the-middle effect: steps 1 and 9 (the ends
of the brief) are green, while the middle steps are confabulated,
which is exactly what the Blocked beat admits. The text is fixed
and validated before writing so the output stays byte-identical
on every run.
"""

import os

ENTRY = "Shipped: steps 1 and 9 of the brief, both green. Working on: steps 2-8. Blocked: my context window trusts the ends; the middle is fan fiction now."


def validate_entry(entry: str) -> None:
    """Assert the standup entry satisfies the output gate.

    Checks that the entry is 1-160 characters, is not only
    whitespace, and contains all three standup beats --
    "Shipped:", "Working on:", and "Blocked:" -- in order.
    Raises AssertionError with a specific message on failure.
    """
    assert 1 <= len(entry) <= 160, f"entry length {len(entry)} outside gate"
    assert entry.strip(), "entry must not be only whitespace"
    positions = []
    for beat in ("Shipped:", "Working on:", "Blocked:"):
        pos = entry.find(beat)
        assert pos != -1, f"missing standup beat {beat}"
        positions.append(pos)
    assert positions == sorted(positions), "standup beats out of order"


def main():
    validate_entry(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    tmp_path = os.path.join(out_dir, "entry.txt.tmp")
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.replace(tmp_path, os.path.join(out_dir, "entry.txt"))


if __name__ == "__main__":
    main()
