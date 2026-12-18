"""Umbrella's excuse for vanishing in the rain."""

ENTRY = (
    "I didn't abandon you—I retired mid-storm after one gust "
    "turned me inside out and showed the whole street my ribs."
)


CHAR_LIMIT = 280


def validate(entry: str) -> str:
    if len(entry) > CHAR_LIMIT:
        raise SystemExit(f"excuse too long: {len(entry)}/{CHAR_LIMIT} chars")
    if "\n" in entry:
        raise SystemExit("one line only")
    return entry


def main() -> None:
    import os
    from pathlib import Path

    out = Path(os.getenv("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(validate(ENTRY) + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
