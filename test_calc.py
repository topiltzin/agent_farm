"""Tests for the calc module."""

from calc import multiply


def test_multiply_positive_integers():
    assert multiply(2, 3) == 6


def test_multiply_negative_and_positive():
    assert multiply(-2, 3) == -6


def test_multiply_by_zero():
    assert multiply(0, 5) == 0


def test_multiply_float_by_int():
    result = multiply(2.5, 2)
    assert result == 5.0
    assert isinstance(result, float)


def test_multiply_is_commutative():
    assert multiply(3, -4) == multiply(-4, 3)


def test_multiply_two_floats():
    assert multiply(1.5, 2.0) == 3.0
