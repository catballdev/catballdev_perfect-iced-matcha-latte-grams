"""Emit the iced matcha latte entry from line.txt to entry.txt deterministically."""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return MAKEFUN_OUTPUT_DIR when non-empty, otherwise fall back to /output."""
    # Treat an unset or empty environment variable identically for evaluator safety.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy line.txt verbatim to entry.txt in the configured output directory."""
    # Resolve relative to this script so execution from any working directory works.
    recipe_path = Path(__file__).resolve().parent / "line.txt"
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    # Preserve exact UTF-8 bytes deterministically and ensure world-readable permissions.
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(recipe_path.read_bytes())
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
