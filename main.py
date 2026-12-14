"""Five alarms, one purring cat, and a human billed as furniture."""

import os
from pathlib import Path

LINE = (
    "I set five alarms; my cat sat on the phone, purred through "
    "all of them, and billed me as a mattress."
)


def output_path() -> Path:
    directory = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    return directory / "entry.txt"


def run() -> None:
    path = output_path()
    with path.open("w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print("overslept excuse saved:", path)


if __name__ == "__main__":
    run()
