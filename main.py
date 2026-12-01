"""Write the Release Notes From Real Life make.fun bounty entry."""

from pathlib import Path
import tempfile

ENTRY_LINE = (
    "v2.0.1 — Owns 23 reusable shopping bags; remembered to bring one on 0 trips. "
    "Bag pile reclassified from bug to feature."
)


def write_entry(line: str) -> Path:
    """Validate and write the single-line entry to /output/entry.txt with fallbacks."""
    assert 1 <= len(line) <= 160, f"Entry must be 1 to 160 characters, got {len(line)}"
    assert line.strip(), "Entry must not be only whitespace"

    candidates = [
        Path("/output/entry.txt"),
        Path(tempfile.gettempdir()) / "entry.txt",
        Path(__file__).resolve().parent / "output" / "entry.txt",
    ]

    last_error: OSError | None = None
    for target in candidates:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open("w", encoding="utf-8", newline="") as f:
                f.write(line)
            return target
        except OSError as exc:
            last_error = exc

    raise RuntimeError("Failed to write entry to all candidate locations") from last_error


def main() -> None:
    written_path = write_entry(ENTRY_LINE)
    print(f"Path: {written_path}")
    print(f"Characters: {len(ENTRY_LINE)}")


if __name__ == "__main__":
    main()
