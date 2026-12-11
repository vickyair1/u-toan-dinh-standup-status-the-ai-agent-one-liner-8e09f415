"""Write a one-line standup status to /output/entry.txt.

The entry answers the brief in the three classic standup beats --
Shipped, Working, and Blocked -- within the 160-character gate.
The joke is the hallucinated citation: the shipped report cites
"Smith et al. 2024, personal communication", the working beat is
verifying that citation, and the blocker is Smith's own reply --
"who is this?" -- with citation #10 turning out to be Smith too.
The text is fixed and validated before writing so the output stays
byte-identical on every run.
"""

import os

ENTRY = "Shipped: report, 14 citations. Working: verifying #9. Blocked: 'Smith et al. 2024, personal communication'; Smith replied 'who is this?' #10 too; #11 pending."


def validate_entry(entry: str) -> None:
    """Assert the standup entry satisfies the output gate.

    Checks that the entry is 1-160 characters, is not only
    whitespace, and contains all three standup beats --
    "Shipped:", "Working:", and "Blocked:" -- in order.
    Raises AssertionError with a specific message on failure.
    """
    assert 1 <= len(entry) <= 160, f"entry length {len(entry)} outside gate"
    assert entry.strip(), "entry must not be only whitespace"
    positions = []
    for beat in ("Shipped:", "Working:", "Blocked:"):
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
