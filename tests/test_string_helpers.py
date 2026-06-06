"""Comprehensive tests for string_helpers module."""

import pytest

from src.utils.string_helpers import (
    caesar_cipher,
    camel_to_snake,
    is_palindrome,
    levenshtein_distance,
    reverse,
    slugify,
    snake_to_camel,
    truncate,
    word_count,
)


class TestReverse:
    def test_simple(self):
        assert reverse("hello") == "olleh"

    def test_empty(self):
        assert reverse("") == ""

    def test_single_char(self):
        assert reverse("a") == "a"

    def test_spaces(self):
        assert reverse("a b") == "b a"


class TestIsPalindrome:
    def test_palindrome(self):
        assert is_palindrome("racecar") is True

    def test_not_palindrome(self):
        assert is_palindrome("hello") is False

    def test_case_insensitive(self):
        assert is_palindrome("Madam") is True

    def test_with_spaces_and_punctuation(self):
        assert is_palindrome("A man, a plan, a canal: Panama") is True

    def test_empty_string(self):
        assert is_palindrome("") is True


class TestCaesarCipher:
    def test_shift_forward(self):
        assert caesar_cipher("abc", 3) == "def"

    def test_wraps_around(self):
        assert caesar_cipher("xyz", 3) == "abc"

    def test_preserves_case(self):
        assert caesar_cipher("Hello", 1) == "Ifmmp"

    def test_non_alpha_unchanged(self):
        assert caesar_cipher("a b!c", 1) == "b c!d"

    def test_negative_shift(self):
        assert caesar_cipher("def", -3) == "abc"


class TestWordCount:
    def test_simple(self):
        assert word_count("the cat sat on the mat") == {
            "the": 2,
            "cat": 1,
            "sat": 1,
            "on": 1,
            "mat": 1,
        }

    def test_case_insensitive(self):
        assert word_count("Hello hello HELLO") == {"hello": 3}

    def test_empty(self):
        assert word_count("") == {}

    def test_contractions(self):
        counts = word_count("don't stop, can't stop")
        assert counts["don't"] == 1
        assert counts["can't"] == 1
        assert counts["stop"] == 2


class TestTruncate:
    def test_no_truncation(self):
        assert truncate("hello", 10) == "hello"

    def test_truncates_with_suffix(self):
        assert truncate("hello world", 8) == "hello..."

    def test_custom_suffix(self):
        assert truncate("hello world", 8, suffix="~") == "hello w~"

    def test_max_length_zero(self):
        assert truncate("hello", 0) == ""

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="max_length must be non-negative"):
            truncate("text", -1)

    def test_max_shorter_than_suffix(self):
        assert truncate("hello world", 2) == "he"


class TestSlugify:
    def test_simple(self):
        assert slugify("Hello World") == "hello-world"

    def test_special_chars(self):
        assert slugify("Hello, World! #1") == "hello-world-1"

    def test_extra_whitespace(self):
        assert slugify("  lots   of   spaces  ") == "lots-of-spaces"

    def test_unicode(self):
        assert slugify("cafe\u0301") == "cafe"


class TestCamelToSnake:
    def test_camel_case(self):
        assert camel_to_snake("camelCase") == "camel_case"

    def test_pascal_case(self):
        assert camel_to_snake("PascalCase") == "pascal_case"

    def test_multiple_words(self):
        assert camel_to_snake("myHTTPClient") == "my_http_client"


class TestSnakeToCamel:
    def test_to_camel(self):
        assert snake_to_camel("my_variable_name") == "myVariableName"

    def test_to_pascal(self):
        assert snake_to_camel("my_variable_name", pascal=True) == "MyVariableName"

    def test_single_word(self):
        assert snake_to_camel("hello") == "hello"


class TestLevenshteinDistance:
    def test_identical(self):
        assert levenshtein_distance("abc", "abc") == 0

    def test_one_insertion(self):
        assert levenshtein_distance("abc", "abcd") == 1

    def test_one_deletion(self):
        assert levenshtein_distance("abcd", "abc") == 1

    def test_one_substitution(self):
        assert levenshtein_distance("abc", "axc") == 1

    def test_empty_strings(self):
        assert levenshtein_distance("", "") == 0
        assert levenshtein_distance("abc", "") == 3
        assert levenshtein_distance("", "abc") == 3

    def test_kitten_sitting(self):
        assert levenshtein_distance("kitten", "sitting") == 3
