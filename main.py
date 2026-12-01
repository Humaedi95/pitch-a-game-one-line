"""PERCENT COMPLETE - a one-line game pitch.

Writes a single pitch line (140 characters) for the original game
"PERCENT COMPLETE" to /output/entry.txt.

The game: you are the only character in a video game who knows the
loading bar is a countdown, and you must outrun it through levels that
are still half-loaded before it reaches 100% and deletes you.
"""

import os
from pathlib import Path

PITCH = (
    "PERCENT COMPLETE: you're the only one who knows the loading bar "
    "is a countdown - outrun it through half-loaded levels before it "
    "deletes you."
)

assert 1 <= len(PITCH) <= 140, f"pitch must be 1-140 chars, got {len(PITCH)}"


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(PITCH + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
