from decimal import Decimal

import pytest

from calculator.input_utils import parse_number


def test_parse_decimal_number() -> None:
    assert parse_number("12.5") == Decimal("12.5")


def test_parse_scientific_notation() -> None:
    assert parse_number("1e1000") == Decimal("1e1000")


def test_parse_complex_number_with_j() -> None:
    assert parse_number("3+4j") == complex(3, 4)


def test_parse_complex_number_with_i() -> None:
    assert parse_number("3+4i") == complex(3, 4)


def test_parse_invalid_number() -> None:
    with pytest.raises(ValueError, match="Invalid number. Please enter a valid number."):
        parse_number("hello")
