"""Write the one-line cat text entry for the make.fun competition."""

import os
from pathlib import Path

ENTRY = "locked out again. taught the dog the door handle. see you in 4 minutes."


def main() -> None:
    if not 1 <= len(ENTRY) <= 120:
        raise ValueError("entry length out of range")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be one line")
    if ENTRY != ENTRY.strip():
        raise ValueError("entry must not have surrounding whitespace")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
