"""Write the one-line commit message entry to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = "refactor(ai): renamed one variable; 214 files changed, 213 out of solidarity. Tests pass — I checked one!"
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError("entry must be 1 to 140 characters")
    if "\n" in ENTRY or not ENTRY.strip():
        raise ValueError("entry must be one non-blank line")
    payload = ENTRY.encode("utf-8")
    if payload.decode("utf-8") != ENTRY:
        raise ValueError("entry must round-trip as UTF-8")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_bytes(payload)
    os.chmod(OUTPUT, 0o644)
    if OUTPUT.read_bytes() != payload:
        raise IOError("written entry does not match expected bytes")


if __name__ == "__main__":
    main()
