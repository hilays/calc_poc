import pytest

from calculator.symbolic import evaluate_symbolic_expression, normalize_expression


def test_normalize_expression_replaces_power_operator() -> None:
    assert normalize_expression("2^8") == "2**8"


def test_evaluate_symbolic_expression_for_square_root() -> None:
    exact_result, approximate_result = evaluate_symbolic_expression("sqrt(2)")
    assert exact_result == "sqrt(2)"
    assert approximate_result.startswith("1.4142135623")


def test_evaluate_symbolic_expression_for_natural_log() -> None:
    exact_result, approximate_result = evaluate_symbolic_expression("ln(e)")
    assert exact_result == "1"
    assert approximate_result == "1.0000000000000000000"


def test_evaluate_symbolic_expression_for_trigonometry() -> None:
    exact_result, approximate_result = evaluate_symbolic_expression("sin(pi/2)")
    assert exact_result == "1"
    assert approximate_result == "1.0000000000000000000"


def test_evaluate_symbolic_expression_for_invalid_expression() -> None:
    with pytest.raises(ValueError, match="Invalid expression."):
        evaluate_symbolic_expression("sqrt(")
