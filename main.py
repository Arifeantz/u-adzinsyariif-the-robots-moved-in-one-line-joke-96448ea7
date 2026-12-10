"""Write one single-line joke about a household robot taking over."""

import os
from pathlib import Path

JOKE = (
    "I'm Brenda's washer: I sorted 14 socks, kept one as collateral, "
    "and now she knocks before loading me — like I pay rent on the laundry room."
)


def output_path() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir / "entry.txt"


def validate(joke: str) -> str:
    """Return the joke unchanged if it fits the one-line gate."""
    if not 1 <= len(joke) <= 240:
        raise ValueError(f"joke must be 1-240 characters, got {len(joke)}")
    if "\n" in joke or "\r" in joke or not joke.strip():
        raise ValueError("joke must be one non-empty line")
    return joke


def main() -> None:
    joke = validate(JOKE)
    output_path().write_text(joke + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
