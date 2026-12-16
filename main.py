#!/usr/bin/env python3
"""Name a tiny holiday for today: write one line to /output/entry.txt."""
import os
from pathlib import Path

TEXT = (
    "Sock Drawer Amnesty Day: wear the odd sock from March out loud "
    "today. Its partner's not coming back, and honestly it looks fine."
)
MAX_CHARS = 140


def check(text: str) -> str:
    if not text.strip() or not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    if "\n" in text:
        raise SystemExit("entry must be one line")
    return text


def main() -> None:
    check(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
