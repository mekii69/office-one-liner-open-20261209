"""Office one-liner entry.

Writes exactly one original joke about office life to
/output/entry.txt. Deterministic, standard library only,
no network, no input files, no randomness.
"""

from pathlib import Path

JOKE = (
    "My manager said I need more visibility to get promoted, "
    "so now I stand right behind him on video calls and wave "
    "whenever he presents my spreadsheet as his own work."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    text = JOKE.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError("joke must be 1 to 280 characters")
    if not text.strip():
        raise ValueError("joke must not be only whitespace")
    text.encode("utf-8")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
