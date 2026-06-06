"""String manipulation utility functions."""

from __future__ import annotations

import re
import unicodedata


def reverse(s: str) -> str:
    """Return the reverse of *s*."""
    return s[::-1]


def is_palindrome(s: str) -> bool:
    """Check if *s* is a palindrome (case-insensitive, alphanumeric only)."""
    cleaned = re.sub(r"[^a-z0-9]", "", s.lower())
    return cleaned == cleaned[::-1]


def caesar_cipher(text: str, shift: int) -> str:
    """Apply a Caesar cipher with the given *shift* to *text*."""
    result: list[str] = []
    for ch in text:
        if ch.isalpha():
            base = ord("A") if ch.isupper() else ord("a")
            result.append(chr((ord(ch) - base + shift) % 26 + base))
        else:
            result.append(ch)
    return "".join(result)


def word_count(text: str) -> dict[str, int]:
    """Return a mapping of word -> count (case-insensitive)."""
    words = re.findall(r"[a-z0-9]+(?:'[a-z]+)?", text.lower())
    counts: dict[str, int] = {}
    for w in words:
        counts[w] = counts.get(w, 0) + 1
    return counts


def truncate(text: str, max_length: int, suffix: str = "...") -> str:
    """Truncate *text* to *max_length* characters, appending *suffix* if truncated."""
    if max_length < 0:
        raise ValueError("max_length must be non-negative")
    if len(text) <= max_length:
        return text
    if max_length < len(suffix):
        return text[:max_length]
    return text[: max_length - len(suffix)] + suffix


def slugify(text: str) -> str:
    """Convert *text* to a URL-friendly slug."""
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    text = re.sub(r"[^\w\s-]", "", text).strip().lower()
    return re.sub(r"[-\s]+", "-", text)


def camel_to_snake(name: str) -> str:
    """Convert a camelCase or PascalCase *name* to snake_case."""
    s1 = re.sub(r"(.)([A-Z][a-z]+)", r"\1_\2", name)
    return re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", s1).lower()


def snake_to_camel(name: str, pascal: bool = False) -> str:
    """Convert a snake_case *name* to camelCase (or PascalCase if *pascal* is True)."""
    parts = name.split("_")
    if pascal:
        return "".join(p.capitalize() for p in parts)
    return parts[0] + "".join(p.capitalize() for p in parts[1:])


def levenshtein_distance(s1: str, s2: str) -> int:
    """Return the Levenshtein edit distance between *s1* and *s2*."""
    if len(s1) < len(s2):
        return levenshtein_distance(s2, s1)
    if len(s2) == 0:
        return len(s1)
    prev_row = list(range(len(s2) + 1))
    for i, c1 in enumerate(s1):
        curr_row = [i + 1]
        for j, c2 in enumerate(s2):
            insertions = prev_row[j + 1] + 1
            deletions = curr_row[j] + 1
            substitutions = prev_row[j] + (c1 != c2)
            curr_row.append(min(insertions, deletions, substitutions))
        prev_row = curr_row
    return prev_row[-1]
