"""Emit the wallet's one honest line for the morning after payday."""

import os
from pathlib import Path

HONEST_LINE = (
    "Yesterday I swore we'd save the whole $1,940 paycheck; by 8 a.m. "
    "rent took $1,674, I'd blown $260 on midnight sneakers, and kept "
    "$6 for bus fare."
)


def destination() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    folder = Path(configured) if configured else Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    # Self-check against the competition gate before writing anything.
    assert 1 <= len(HONEST_LINE) <= 200, f"line is {len(HONEST_LINE)} chars"
    assert "\n" not in HONEST_LINE, "entry must stay on one line"
    destination().write_text(HONEST_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
