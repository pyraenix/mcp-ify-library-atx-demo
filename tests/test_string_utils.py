"""Tests for string_utils module."""

from src.string_utils import slugify, truncate, word_count, extract_emails, camel_to_snake


def test_slugify_basic():
    assert slugify("Hello World") == "hello-world"


def test_slugify_special_chars():
    assert slugify("What's up? 100% done!") == "whats-up-100-done"


def test_slugify_custom_separator():
    assert slugify("Hello World", separator="_") == "hello_world"


def test_truncate_short_text():
    assert truncate("Hi", max_length=10) == "Hi"


def test_truncate_long_text():
    result = truncate("This is a long sentence that needs truncating", max_length=20)
    assert len(result) <= 20
    assert result.endswith("...")


def test_word_count():
    assert word_count("one two three") == 3


def test_word_count_empty():
    assert word_count("") == 0
    assert word_count("   ") == 0


def test_extract_emails():
    text = "Contact us at hello@example.com or support@test.org"
    emails = extract_emails(text)
    assert "hello@example.com" in emails
    assert "support@test.org" in emails


def test_extract_emails_none():
    assert extract_emails("no emails here") == []


def test_camel_to_snake():
    assert camel_to_snake("camelCase") == "camel_case"
    assert camel_to_snake("PascalCase") == "pascal_case"
    assert camel_to_snake("getHTTPResponse") == "get_http_response"
