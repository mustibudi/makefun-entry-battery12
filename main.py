"""The battery gets the last word this time."""

import os
from pathlib import Path

LIMIT = 140
EXCUSE = (
    "I died at 12% lighting your hunt for the charger "
    "you'd been sleeping on all night."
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
