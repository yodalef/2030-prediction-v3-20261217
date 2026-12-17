"""A tiny 2030 forecast, written for a one-line contest."""

import os
from pathlib import Path

# Grandma has clearly read the manual the rest of us skipped.
CEILING = 160
FORECAST = (
    "By 2030, Grandma will host our Sunday video call from her smart "
    "glasses while stirring soup, then politely teach us which button "
    "unmutes the dog."
)


def emit() -> None:
    if not 1 <= len(FORECAST) <= CEILING:
        raise ValueError(f"forecast length {len(FORECAST)} breaks the gate")
    destination = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(FORECAST, encoding="utf-8")
    print(len(FORECAST))


if __name__ == "__main__":
    emit()
