"""A Coupon With Anxiety — one honest line from a wallet, the day after payday."""

import os
from pathlib import Path

HONEST_LINE = (
    "Yesterday I held $1,840 like a landlord; today I'm at $37.12 after "
    "$1,150 rent, a $420 dentist bill, and a $233 grocery run I swore was "
    "'just milk' — I'm a coupon with anxiety now."
)


def pick_output_folder() -> Path:
    for variable in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        configured = os.environ.get(variable)
        if configured:
            return Path(configured)
    return Path("/output")


def main() -> None:
    assert 1 <= len(HONEST_LINE) <= 200, "entry must fit within 1-200 characters"
    assert "\n" not in HONEST_LINE and "\r" not in HONEST_LINE, "entry must stay on one line"
    folder = pick_output_folder()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(HONEST_LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
