from decimal import Decimal

import pytest

from calculator.operations import calculate, format_number


def test_calculate_addition() -> None:
    assert calculate(Decimal("2"), Decimal("3"), "+") == Decimal("5")


def test_calculate_subtraction() -> None:
    assert calculate(Decimal("10"), Decimal("4"), "-") == Decimal("6")


def test_calculate_multiplication() -> None:
    assert calculate(Decimal("6"), Decimal("7"), "*") == Decimal("42")


def test_calculate_division() -> None:
    assert calculate(Decimal("8"), Decimal("2"), "/") == Decimal("4")


def test_calculate_power() -> None:
    assert calculate(Decimal("2"), Decimal("3"), "^") == Decimal("8")


def test_calculate_large_power_returns_decimal() -> None:
    result = calculate(Decimal("100000000"), Decimal("100000000"), "^")
    assert isinstance(result, Decimal)
    assert "E+" in format_number(result)


def test_calculate_complex_power() -> None:
    assert calculate(Decimal("-9"), Decimal("0.5"), "^") == complex(0, 3)


def test_calculate_complex_input_addition() -> None:
    assert calculate(complex(2, 3), Decimal("4"), "+") == complex(6, 3)


def test_calculate_division_by_zero() -> None:
    with pytest.raises(ZeroDivisionError, match="Division by zero is not allowed."):
        calculate(Decimal("8"), Decimal("0"), "/")


def test_format_number_with_integer_value() -> None:
    assert format_number(Decimal("5.0")) == "5"


def test_format_number_with_decimal_value() -> None:
    assert format_number(Decimal("5.25")) == "5.25"


def test_format_number_with_complex_value() -> None:
    assert format_number(complex(3, -4)) == "3-4j"
