#!/usr/bin/env python3
"""Write one sentence describing a genius instant-noodle upgrade."""

import os
from pathlib import Path

ENTRY = (
    "Stir a beaten egg and frozen peas into the boiling broth, finish "
    "with chili oil, scallions, and a squeeze of lime, and instant "
    "noodles taste like a tiny ramen shop."
)


def validate(line: str) -> None:
    """Ensure the entry fits the single-sentence, 180-character gate."""
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 180:
        raise ValueError(f"entry must be 1-180 characters, got {len(line)}")
    if "http://" in line or "https://" in line or "www." in line:
        raise ValueError("entry must not contain links")
    if not line.isascii():
        raise ValueError("entry must be plain ASCII text")
    # Exactly one sentence-ending mark, and it must end the line.
    terminators = [char for char in line if char in ".!?"]
    if terminators != ["."] or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path.cwd())
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    expected = (ENTRY + "\n").encode("utf-8")
    entry_path.write_bytes(expected)
    # Read back and compare byte-for-byte so a truncated or altered
    # write fails loudly instead of silently shipping a bad entry.
    if entry_path.read_bytes() != expected:
        raise RuntimeError("entry.txt read-back did not match the entry line")
    print(ENTRY)


if __name__ == "__main__":
    main()
