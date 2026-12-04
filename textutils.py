"""Small text utilities.

Currently provides :func:`slugify`, which turns arbitrary text into a
lowercase, hyphen-joined slug suitable for URLs or filenames.

Importing this module has no side effects; any demo code lives under the
``if __name__ == "__main__":`` guard at the bottom of the file.
"""

import re

__all__ = ["slugify"]

# Runs of anything that is not an ASCII letter or digit act as word separators.
# ``str.lower()`` does not normalise non-ASCII characters such as "ä" or "ß",
# so those are treated as separators as well.
_SEPARATORS = re.compile(r"[^a-z0-9]+")


def slugify(text):
    """Convert text into a lowercase slug with words joined by '-'.

    The input is lowercased, then split on runs of whitespace, hyphens,
    underscores and any other non-alphanumeric character.  The resulting
    non-empty words are joined with a single ``"-"``, so leading and trailing
    separators are dropped.

    Examples::

        >>> slugify("  Hello, World!  ")
        'hello-world'
        >>> slugify("Already-slugged text")
        'already-slugged-text'
        >>> slugify("!!!")
        ''

    Args:
        text: The string to convert.

    Returns:
        str: The slug.  An empty string yields ``""``, and a string without any
        alphanumeric characters (e.g. ``"!!!"``) also yields ``""``.

    Raises:
        TypeError: If ``text`` is not a string.  Non-string input is rejected
            explicitly rather than being coerced with ``str()`` so that
            mistakes surface early.
    """
    if not isinstance(text, str):
        raise TypeError(
            "slugify() expects a str, got {}".format(type(text).__name__)
        )

    words = _SEPARATORS.split(text.lower())
    return "-".join(word for word in words if word)


if __name__ == "__main__":  # pragma: no cover - manual demo only
    for sample in ("  Hello, World!  ", "Python 3.11 Rocks", "!!!", ""):
        print(repr(sample), "->", repr(slugify(sample)))
