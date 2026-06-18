"""String utility functions — a simple library to be wrapped as an MCP server."""

import re
import unicodedata


def slugify(text: str, separator: str = "-") -> str:
    """Convert text to a URL-friendly slug.

    Args:
        text: Input string to slugify.
        separator: Character to use between words (default: hyphen).

    Returns:
        Lowercase slug with special characters removed.
    """
    text = unicodedata.normalize("NFKD", text)
    text = text.encode("ascii", "ignore").decode("ascii")
    text = re.sub(r"[^\w\s-]", "", text).strip().lower()
    return re.sub(r"[-\s]+", separator, text)


def truncate(text: str, max_length: int = 100, suffix: str = "...") -> str:
    """Truncate text to a maximum length, adding a suffix if truncated.

    Args:
        text: Input string.
        max_length: Maximum length of output (including suffix).
        suffix: String to append when truncated.

    Returns:
        Truncated string, or original if shorter than max_length.
    """
    if len(text) <= max_length:
        return text
    return text[: max_length - len(suffix)].rstrip() + suffix


def word_count(text: str) -> int:
    """Count the number of words in text.

    Args:
        text: Input string.

    Returns:
        Number of whitespace-separated words.
    """
    return len(text.split()) if text.strip() else 0


def extract_emails(text: str) -> list[str]:
    """Extract all email addresses from text.

    Args:
        text: Input string potentially containing email addresses.

    Returns:
        List of extracted email addresses (lowercase).
    """
    pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    return [email.lower() for email in re.findall(pattern, text)]


def camel_to_snake(text: str) -> str:
    """Convert camelCase or PascalCase to snake_case.

    Args:
        text: Input string in camelCase or PascalCase.

    Returns:
        String converted to snake_case.
    """
    text = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1_\2", text)
    text = re.sub(r"([a-z\d])([A-Z])", r"\1_\2", text)
    return text.lower()
