import pytest

from calculator.gui import (
    append_token,
    backspace_text,
    evaluate_expression,
    evaluate_symbolic_display,
)


def test_append_token() -> None:
    assert append_token("12", "3") == "123"


def test_backspace_text() -> None:
    assert backspace_text("12.3") == "12."


def test_backspace_text_on_empty_string() -> None:
    assert backspace_text("") == ""


def test_evaluate_expression_for_decimal_values() -> None:
    assert evaluate_expression("2", "3", "+") == "2 + 3 = 5"


def test_evaluate_expression_for_scientific_notation() -> None:
    assert evaluate_expression("1e3", "2", "*") == "1E+3 * 2 = 2E+3"


def test_evaluate_expression_for_complex_values() -> None:
    assert evaluate_expression("3+4j", "2", "+") == "3+4j + 2 = 5+4j"


def test_evaluate_expression_for_division_by_zero() -> None:
    with pytest.raises(ZeroDivisionError, match="Division by zero is not allowed."):
        evaluate_expression("8", "0", "/")


def test_evaluate_symbolic_display() -> None:
    exact_line, approximation = evaluate_symbolic_display("sqrt(16)")
    assert exact_line == "sqrt(16) = 4"
    assert approximation == "4.0000000000000000000"
