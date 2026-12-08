"""The Hundred-Play Pitch Jam.

The program writes a game pitch in exactly four lines to
/output/entry.txt: Name, Hook, Core loop, and Why replay. It also
prints the pitch to stdout for a local run.
"""

import os
from pathlib import Path

LINES = [
    "Name: Last Train Home",
    "Hook: You play the conductor of the last train out of town, seating strangers who each hate one thing about their seat.",
    "Core loop: In the first 30 seconds you meet three passengers, learn what each one refuses to sit next to, and seat them all before the train pulls out.",
    "Why replay: Every night deals a new route, new passengers, and new seating rules, so no two journeys - and no two disasters - ever repeat.",
]

MAX_CHARS = 800
MAX_WORDS = 120


def validate(lines: list) -> str:
    """Gate the entry: exactly four lines, 1-800 chars, at most 120 words.

    Also enforces a UTF-8 byte-length ceiling and requires all four
    labelled lines (Name, Hook, Core loop, Why replay), so a pitch
    missing a section cannot pass as the entry.
    """
    if len(lines) != 4:
        raise ValueError(f"entry must be exactly 4 lines, got {len(lines)}")
    text = "\n".join(line.strip() for line in lines)
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    if len(text.encode("utf-8")) > 1000:
        raise ValueError("entry must be at most 1000 UTF-8 bytes")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry must be at most {MAX_WORDS} words, got {len(words)}")
    for label in ("Name:", "Hook:", "Core loop:", "Why replay:"):
        if label not in text:
            raise ValueError(f"entry must keep its {label} line")
    return text


def output_path() -> Path:
    """Resolve where entry.txt goes: $OUTPUT_DIR, else /output, else ./out."""
    base = os.environ.get("OUTPUT_DIR") or "/output"
    try:
        path = Path(base)
        path.mkdir(parents=True, exist_ok=True)
        probe = path / ".write-test"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
        return path / "entry.txt"
    except OSError:
        fallback = Path("out")
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback / "entry.txt"


def main() -> None:
    text = validate(LINES)
    target = output_path()
    target.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
