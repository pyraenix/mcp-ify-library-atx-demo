"""MCP Server exposing string-utils functions as tools."""

import json

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("string-utils")


@mcp.tool()
def slugify(text: str, separator: str = "-") -> str:
    """Convert text to a URL-friendly slug.

    Args:
        text: Input string to slugify.
        separator: Character to use between words (default: hyphen).
    """
    from src.string_utils import slugify as _slugify

    return _slugify(text, separator)


@mcp.tool()
def truncate(text: str, max_length: int = 100, suffix: str = "...") -> str:
    """Truncate text to a maximum length, adding a suffix if truncated.

    Args:
        text: Input string.
        max_length: Maximum length of output (including suffix).
        suffix: String to append when truncated.
    """
    from src.string_utils import truncate as _truncate

    return _truncate(text, max_length, suffix)


@mcp.tool()
def word_count(text: str) -> str:
    """Count the number of words in text.

    Args:
        text: Input string.
    """
    from src.string_utils import word_count as _word_count

    return str(_word_count(text))


@mcp.tool()
def extract_emails(text: str) -> str:
    """Extract all email addresses from text.

    Args:
        text: Input string potentially containing email addresses.
    """
    from src.string_utils import extract_emails as _extract_emails

    return json.dumps(_extract_emails(text))


@mcp.tool()
def camel_to_snake(text: str) -> str:
    """Convert camelCase or PascalCase to snake_case.

    Args:
        text: Input string in camelCase or PascalCase.
    """
    from src.string_utils import camel_to_snake as _camel_to_snake

    return _camel_to_snake(text)


@mcp.resource("config://project-info")
def get_project_info() -> str:
    """Return project configuration from pyproject.toml."""
    with open("pyproject.toml") as f:
        return f.read()


if __name__ == "__main__":
    mcp.run(transport="stdio")
