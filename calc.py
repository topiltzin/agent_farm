"""Simple calculator utilities.

This module provides basic arithmetic helpers as plain, importable
functions. Importing the module has no side effects.
"""


def multiply(a, b):
    """Return the product of two numbers."""
    return a * b


if __name__ == "__main__":  # pragma: no cover
    # Small demonstration of the module, only run as a script.
    print(multiply(2, 3))
