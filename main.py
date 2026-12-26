"""The battery gets the last word this time."""

import os
from pathlib import Path

LIMIT = 140
EXCUSE = (
    "Sorry, Mom \u2014 my last 12% died as a flashlight at 2:14 a.m., "
    "lighting his hunt for the charger in his hand."
)


def main():
    assert "12%" in EXCUSE
    assert "\n" not in EXCUSE and len(EXCUSE) <= LIMIT
    out = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(EXCUSE, encoding="utf-8")
    out.chmod(0o644)
    # Read it back; a truncated write should fail here, not later.
    assert out.read_text(encoding="utf-8") == EXCUSE


if __name__ == "__main__":
    main()
