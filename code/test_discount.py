"""A discount.py tesztjei. Indítás: python -m pytest"""

import pytest

from discount import apply_discount


def test_simple_discount():
    assert apply_discount(1000, 20) == 800


def test_no_discount():
    assert apply_discount(1000, 0) == 1000


def test_wrong_percent():
    with pytest.raises(ValueError):
        apply_discount(1000, 150)
