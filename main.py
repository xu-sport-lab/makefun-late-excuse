#!/usr/bin/env python3
"""Write a one-line excuse for being late to /output/entry.txt."""
from pathlib import Path
ENTRY = "My cat sat on my alarm, my phone, and my dignity, so I arrived exactly one existential crisis late."
def main():
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
if __name__ == "__main__":
    main()
