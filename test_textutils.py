"""Tests for textutils.slugify."""

import pytest

from textutils import slugify


def test_simple_words():
    assert slugify("Hello World") == "hello-world"


def test_strips_punctuation_and_whitespace():
    assert slugify("  Hello, World!  ") == "hello-world"


def test_existing_hyphens_are_separators():
    assert slugify("Already-slugged text") == "already-slugged-text"


def test_collapses_multiple_spaces():
    assert slugify("Multiple   spaces") == "multiple-spaces"


def test_empty_string():
    assert slugify("") == ""


def test_only_non_alphanumeric():
    assert slugify("!!!") == ""


def test_digits_are_separate_words():
    assert slugify("Python 3.11 Rocks") == "python-3-11-rocks"


def test_underscores_and_mixed_separators():
    assert slugify("snake_case_and-kebab  mix") == "snake-case-and-kebab-mix"


def test_result_is_lowercase_only():
    assert slugify("MiXeD CaSe") == "mixed-case"


def test_non_string_raises_type_error():
    with pytest.raises(TypeError):
        slugify(None)


def test_non_string_number_raises_type_error():
    with pytest.raises(TypeError):
        slugify(123)
