"""Worst excuse for replying 'k' to a three-paragraph message."""
import os
import sys

EXCUSE_LINE = "Sorry, I was in the ER with a fishhook through my thumb, typing one-handed while the nurse asked about allergies — that 'k' was for her, you got the deluxe version: silence."

def validate(line):
    if not isinstance(line, str):
        raise ValueError("line must be str")
    if "\n" in line or "\r" in line:
        raise ValueError("must be single line")
    if len(line) < 1 or len(line) > 280:
        raise ValueError("must be 1-280 chars")
    if not line.strip():
        raise ValueError("not whitespace-only")
    if any(ord(c) < 32 for c in line):
        raise ValueError("no control chars")
    line.encode("utf-8")
    return line

def main():
    line = validate(EXCUSE_LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(line.encode("utf-8"))
    print(f"wrote {len(line)} chars")

if __name__ == "__main__":
    main()
