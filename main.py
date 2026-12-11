"""Write a one-line AI-agent standup status to entry.txt.

The joke: an AI agent gives its standup update in the classic
Shipped / Working / Blocked format. It shipped a report carrying
14 citations, one of which -- "Smith et al. 2024, personal
communication" -- was hallucinated. The agent is now verifying
citation #9, but it is blocked: the real Smith replied
"who is this?" Citation #10 is Smith too, and #11 is still pending.
"""

import os
import tempfile
from pathlib import Path

ENTRY = (
    "Shipped: report, 14 citations. Working: verifying #9. "
    "Blocked: 'Smith et al. 2024, personal communication'; "
    "Smith replied 'who is this?' #10 too; #11 pending."
)


def validate_entry(entry: str) -> None:
    """Validate the standup line before it is written.

    The entry must be 1-160 characters long, must not consist
    only of whitespace, and must contain the markers "Shipped:",
    "Working:", and "Blocked:" in that order. Raises
    AssertionError with a clear message on any failure.
    """
    if not 1 <= len(entry) <= 160:
        raise AssertionError(
            f"entry length must be 1-160 characters, got {len(entry)}"
        )
    if not entry.strip():
        raise AssertionError("entry must not be only whitespace")
    markers = ("Shipped:", "Working:", "Blocked:")
    position = 0
    for marker in markers:
        index = entry.find(marker, position)
        if index == -1:
            raise AssertionError(
                f"entry must contain marker {marker!r} in order "
                f"('Shipped:', 'Working:', 'Blocked:')"
            )
        position = index + len(marker)


def main() -> None:
    """Validate ENTRY and write it atomically to entry.txt."""
    validate_entry(ENTRY)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    fd, temp_name = tempfile.mkstemp(
        dir=output_dir, prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as temp_file:
            temp_file.write(ENTRY)
        os.replace(temp_name, target)
    except BaseException:
        try:
            os.unlink(temp_name)
        except OSError:
            pass
        raise
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()

