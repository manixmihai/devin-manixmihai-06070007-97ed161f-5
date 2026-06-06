"""Comprehensive tests for validation module."""

from src.utils.validation import (
    is_strong_password,
    is_valid_date,
    is_valid_email,
    is_valid_hex_color,
    is_valid_ipv4,
    is_valid_phone,
    is_valid_url,
    sanitize_html,
    validate_range,
)


class TestIsValidEmail:
    def test_valid_emails(self):
        assert is_valid_email("user@example.com") is True
        assert is_valid_email("user.name+tag@domain.co") is True
        assert is_valid_email("test123@sub.domain.org") is True

    def test_invalid_emails(self):
        assert is_valid_email("") is False
        assert is_valid_email("no-at-sign") is False
        assert is_valid_email("@no-local.com") is False
        assert is_valid_email("user@") is False
        assert is_valid_email("user@.com") is False


class TestIsValidUrl:
    def test_valid_urls(self):
        assert is_valid_url("https://example.com") is True
        assert is_valid_url("http://sub.domain.org/path") is True
        assert is_valid_url("https://example.co.uk/a/b/c") is True

    def test_invalid_urls(self):
        assert is_valid_url("") is False
        assert is_valid_url("ftp://example.com") is False
        assert is_valid_url("not-a-url") is False
        assert is_valid_url("https://") is False


class TestIsValidIpv4:
    def test_valid_addresses(self):
        assert is_valid_ipv4("192.168.1.1") is True
        assert is_valid_ipv4("0.0.0.0") is True
        assert is_valid_ipv4("255.255.255.255") is True

    def test_invalid_addresses(self):
        assert is_valid_ipv4("") is False
        assert is_valid_ipv4("256.1.1.1") is False
        assert is_valid_ipv4("1.2.3") is False
        assert is_valid_ipv4("1.2.3.4.5") is False
        assert is_valid_ipv4("01.02.03.04") is False
        assert is_valid_ipv4("abc.def.ghi.jkl") is False


class TestIsValidDate:
    def test_valid_dates(self):
        assert is_valid_date("2024-01-15") is True
        assert is_valid_date("2000-12-31") is True

    def test_invalid_dates(self):
        assert is_valid_date("not-a-date") is False
        assert is_valid_date("2024-13-01") is False
        assert is_valid_date("2024/01/15") is False

    def test_custom_format(self):
        assert is_valid_date("15/01/2024", "%d/%m/%Y") is True
        assert is_valid_date("2024-01-15", "%d/%m/%Y") is False


class TestIsStrongPassword:
    def test_strong_password(self):
        is_strong, issues = is_strong_password("Str0ng!Pass")
        assert is_strong is True
        assert issues == []

    def test_too_short(self):
        is_strong, issues = is_strong_password("Ab1!")
        assert is_strong is False
        assert "Must be at least 8 characters long" in issues

    def test_missing_uppercase(self):
        is_strong, issues = is_strong_password("lowercase1!")
        assert is_strong is False
        assert "Must contain at least one uppercase letter" in issues

    def test_missing_lowercase(self):
        is_strong, issues = is_strong_password("UPPERCASE1!")
        assert is_strong is False
        assert "Must contain at least one lowercase letter" in issues

    def test_missing_digit(self):
        is_strong, issues = is_strong_password("NoDigits!!")
        assert is_strong is False
        assert "Must contain at least one digit" in issues

    def test_missing_special(self):
        is_strong, issues = is_strong_password("NoSpecial1A")
        assert is_strong is False
        assert "Must contain at least one special character" in issues


class TestIsValidPhone:
    def test_valid_phones(self):
        assert is_valid_phone("5551234567") is True
        assert is_valid_phone("555-123-4567") is True
        assert is_valid_phone("(555) 123-4567") is True
        assert is_valid_phone("+1 555 123 4567") is True
        assert is_valid_phone("15551234567") is True

    def test_invalid_phones(self):
        assert is_valid_phone("123") is False
        assert is_valid_phone("") is False
        assert is_valid_phone("abcdefghij") is False


class TestSanitizeHtml:
    def test_strip_tags(self):
        assert sanitize_html("<b>bold</b>") == "bold"
        assert sanitize_html("<p>paragraph</p>") == "paragraph"

    def test_nested_tags(self):
        assert sanitize_html("<div><span>text</span></div>") == "text"

    def test_no_tags(self):
        assert sanitize_html("plain text") == "plain text"

    def test_empty_string(self):
        assert sanitize_html("") == ""


class TestIsValidHexColor:
    def test_valid_colors(self):
        assert is_valid_hex_color("#fff") is True
        assert is_valid_hex_color("#FFF") is True
        assert is_valid_hex_color("#abcdef") is True
        assert is_valid_hex_color("#123456") is True

    def test_invalid_colors(self):
        assert is_valid_hex_color("") is False
        assert is_valid_hex_color("#gg0000") is False
        assert is_valid_hex_color("fff") is False
        assert is_valid_hex_color("#12345") is False
        assert is_valid_hex_color("#1234567") is False


class TestValidateRange:
    def test_within_range(self):
        ok, msg = validate_range(5, min_val=0, max_val=10)
        assert ok is True
        assert "within range" in msg

    def test_below_min(self):
        ok, msg = validate_range(-1, min_val=0)
        assert ok is False
        assert "below minimum" in msg

    def test_above_max(self):
        ok, msg = validate_range(11, max_val=10)
        assert ok is False
        assert "above maximum" in msg

    def test_no_bounds(self):
        ok, _ = validate_range(9999)
        assert ok is True

    def test_at_boundary(self):
        ok, _ = validate_range(0, min_val=0, max_val=10)
        assert ok is True
        ok, _ = validate_range(10, min_val=0, max_val=10)
        assert ok is True
