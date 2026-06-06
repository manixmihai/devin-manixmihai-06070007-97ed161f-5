"""File-system and I/O utility functions."""

from __future__ import annotations

import csv
import hashlib
import json
import os
from pathlib import Path


def read_json(path: str | Path) -> object:
    """Read and return the parsed contents of a JSON file."""
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def write_json(path: str | Path, data: object, indent: int = 2) -> None:
    """Write *data* as JSON to *path*."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=indent, ensure_ascii=False)


def read_csv(path: str | Path) -> list[dict[str, str]]:
    """Read a CSV file and return a list of row dicts."""
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)


def write_csv(
    path: str | Path,
    rows: list[dict[str, str]],
    fieldnames: list[str] | None = None,
) -> None:
    """Write *rows* (list of dicts) to a CSV file."""
    if not rows:
        return
    if fieldnames is None:
        fieldnames = list(rows[0].keys())
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def file_checksum(path: str | Path, algorithm: str = "sha256") -> str:
    """Return the hex digest of *path* using the given hash algorithm."""
    h = hashlib.new(algorithm)
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()


def ensure_directory(path: str | Path) -> Path:
    """Create *path* (and parents) if it does not exist, then return it."""
    p = Path(path)
    p.mkdir(parents=True, exist_ok=True)
    return p


def list_files(
    directory: str | Path,
    pattern: str = "*",
    recursive: bool = False,
) -> list[Path]:
    """Return paths matching *pattern* in *directory*."""
    d = Path(directory)
    if not d.is_dir():
        raise FileNotFoundError(f"Directory not found: {directory}")
    if recursive:
        return sorted(d.rglob(pattern))
    return sorted(d.glob(pattern))


def file_size_human(path: str | Path) -> str:
    """Return a human-readable file size string for *path*."""
    size = os.path.getsize(path)
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if size < 1024:
            return f"{size:.1f} {unit}"
        size /= 1024
    return f"{size:.1f} PB"


def safe_filename(name: str) -> str:
    """Sanitise *name* so it is safe to use as a file name."""
    keepchars = " ._-()"
    cleaned = "".join(c for c in name if c.isalnum() or c in keepchars).strip()
    return cleaned or "unnamed"
