"""Runnable sample: formatting values with langchain_core string utilities.

This standalone script demonstrates the small, dependency-free helpers in
``langchain_core.utils.strings``. These utilities are handy when you need to turn
structured Python data (dicts, lists, scalars) into a readable, prompt-friendly
string, or when preparing text for storage in PostgreSQL.

Run it with::

    python examples/string_utils_demo.py

This sample was drafted with AI assistance (GitHub Copilot) and reviewed by a
human before submission.
"""

from __future__ import annotations

from langchain_core.utils.strings import (
    comma_list,
    sanitize_for_postgres,
    stringify_dict,
    stringify_value,
)


def demo_stringify_value() -> None:
    """Show how ``stringify_value`` handles different Python types."""
    print("== stringify_value ==")
    print(stringify_value("plain string"))
    print(stringify_value(42))
    print(stringify_value([1, "two", 3.0]))


def demo_stringify_dict() -> None:
    """Render a (possibly nested) dictionary as ``key: value`` lines."""
    print("== stringify_dict ==")
    profile = {
        "name": "Ada",
        "roles": ["admin", "author"],
        "settings": {"theme": "dark", "notifications": True},
    }
    print(stringify_dict(profile))


def demo_comma_list() -> None:
    """Join any iterable into a comma-separated string."""
    print("== comma_list ==")
    print(comma_list(["openai", "anthropic", "mistral"]))
    print(comma_list(range(1, 5)))


def demo_sanitize_for_postgres() -> None:
    """Remove NUL bytes that PostgreSQL text columns cannot store."""
    print("== sanitize_for_postgres ==")
    raw = "Hello\x00world"
    print("removed:", sanitize_for_postgres(raw))
    print("replaced:", sanitize_for_postgres(raw, " "))


def main() -> None:
    """Run every demo in sequence."""
    demo_stringify_value()
    print()
    demo_stringify_dict()
    demo_comma_list()
    print()
    demo_sanitize_for_postgres()


if __name__ == "__main__":
    main()
