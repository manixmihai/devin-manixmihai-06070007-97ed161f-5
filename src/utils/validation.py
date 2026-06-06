"""Input validation utility functions."""

from __future__ import annotations

import re
from datetime import datetime


def is_valid_email(email: str) -> bool:
    """Return whether *email* looks like a valid email address."""
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))


def is_valid_url(url: str) -> bool:
    """Return whether *url* looks like a valid HTTP(S) URL."""
    pattern = r"^https?://[a-zA-Z0-9.-]+(?:\.[a-zA-Z]{2,})(?:/[^\s]*)?$"
    return bool(re.match(pattern, url))


def is_valid_ipv4(address: str) -> bool:
    """Return whether *address* is a valid IPv4 address."""
    parts = address.split(".")
    if len(parts) != 4:
        return False
    for part in parts:
        if not part.isdigit():
            return False
        num = int(part)
        if num < 0 or num > 255:
            return False
        if len(part) > 1 and part[0] == "0":
            return False
    return True


def is_valid_date(date_str: str, fmt: str = "%Y-%m-%d") -> bool:
    """Return whether *date_str* matches the given date format."""
    try:
        datetime.strptime(date_str, fmt)
        return True
    except ValueError:
        return False


def is_strong_password(password: str) -> tuple[bool, list[str]]:
    """Check whether *password* meets strength requirements.

    Returns a tuple of (is_strong, list_of_issues).
    """
    issues: list[str] = []
    if len(password) < 8:
        issues.append("Must be at least 8 characters long")
    if not re.search(r"[A-Z]", password):
        issues.append("Must contain at least one uppercase letter")
    if not re.search(r"[a-z]", password):
        issues.append("Must contain at least one lowercase letter")
    if not re.search(r"\d", password):
        issues.append("Must contain at least one digit")
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        issues.append("Must contain at least one special character")
    return (len(issues) == 0, issues)


def is_valid_phone(phone: str) -> bool:
    """Return whether *phone* matches common US phone formats."""
    cleaned = re.sub(r"[\s\-().]+", "", phone)
    if cleaned.startswith("+1"):
        cleaned = cleaned[2:]
    elif cleaned.startswith("1") and len(cleaned) == 11:
        cleaned = cleaned[1:]
    return bool(re.match(r"^\d{10}$", cleaned))


def sanitize_html(text: str) -> str:
    """Strip HTML tags from *text*."""
    return re.sub(r"<[^>]+>", "", text)


def is_valid_hex_color(color: str) -> bool:
    """Return whether *color* is a valid hex colour code (#RGB or #RRGGBB)."""
    return bool(re.match(r"^#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$", color))


def validate_range(
    value: float,
    min_val: float | None = None,
    max_val: float | None = None,
) -> tuple[bool, str]:
    """Validate that *value* falls within [min_val, max_val].

    Returns (is_valid, message).
    """
    if min_val is not None and value < min_val:
        return False, f"Value {value} is below minimum {min_val}"
    if max_val is not None and value > max_val:
        return False, f"Value {value} is above maximum {max_val}"
    return True, "Value is within range"
