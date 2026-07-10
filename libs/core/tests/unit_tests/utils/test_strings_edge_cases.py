"""Additional edge-case tests for langchain_core string utilities.

These tests complement ``test_strings.py`` by focusing on boundary conditions
such as empty inputs, deeply nested structures, and lazy iterables.

Drafted with AI assistance (GitHub Copilot) and reviewed by a human before
submission.
"""

from collections.abc import Iterator

from langchain_core.utils.strings import (
    comma_list,
    sanitize_for_postgres,
    stringify_dict,
    stringify_value,
)


def test_stringify_value_empty_containers() -> None:
    """Empty dicts and lists should stringify without raising."""
    assert stringify_value({}) == "\n"
    assert stringify_value([]) == ""


def test_stringify_value_deeply_nested() -> None:
    """Nested dicts and lists should be rendered recursively."""
    data = {"outer": {"inner": [1, 2]}}
    result = stringify_value(data)
    assert "outer:" in result
    assert "inner:" in result
    assert "1" in result
    assert "2" in result


def test_stringify_dict_preserves_insertion_order() -> None:
    """Keys should appear in insertion order, one per line."""
    data = {"b": 1, "a": 2, "c": 3}
    result = stringify_dict(data)
    lines = [line for line in result.split("\n") if line]
    assert lines == ["b: 1", "a: 2", "c: 3"]


def test_comma_list_accepts_generator() -> None:
    """comma_list should consume any iterable, including generators."""

    def gen() -> Iterator[int]:
        yield from (10, 20, 30)

    assert comma_list(gen()) == "10, 20, 30"


def test_comma_list_empty() -> None:
    """An empty iterable yields an empty string."""
    assert comma_list([]) == ""


def test_sanitize_for_postgres_only_nul_bytes() -> None:
    """A string of only NUL bytes should collapse to empty (or replacements)."""
    assert sanitize_for_postgres("\x00\x00\x00") == ""
    assert sanitize_for_postgres("\x00\x00", "*") == "**"


def test_sanitize_for_postgres_is_idempotent() -> None:
    """Sanitizing already-clean text should return it unchanged."""
    clean = "no nul bytes here"
    assert sanitize_for_postgres(sanitize_for_postgres(clean)) == clean
