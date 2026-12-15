"""The 5 A.M. alarm-clock text, written to entry.txt (116 of 140 chars)."""

import os
import pathlib

FIRST_HALF = "Good morning. I have snoozed your dignity three times already, "
SECOND_HALF = "so the fourth alarm is legally a hostage negotiation."


def emit() -> None:
    folder = pathlib.Path(os.getenv("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_bytes((FIRST_HALF + SECOND_HALF).encode("utf-8"))


if __name__ == "__main__":
    emit()
