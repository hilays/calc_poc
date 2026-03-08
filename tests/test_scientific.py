import pytest

from calculator.gui import evaluate_scientific_display
from calculator.scientific import evaluate_scientific_expression


def test_evaluate_scientific_expression_for_integration() -> None:
    result_line, info_line = evaluate_scientific_expression("Integrate", "x**2", 0.0, 1.0)
    assert result_line.startswith("Integral of x**2 on [0.0, 1.0] = 0.333333333")
    assert info_line.startswith("Estimated error:")


def test_evaluate_scientific_expression_for_root() -> None:
    result_line, info_line = evaluate_scientific_expression("Root", "x**2 - 2", 1.0, 2.0)
    assert result_line.startswith("Root of x**2 - 2 on [1.0, 2.0] = 1.414213562")
    assert info_line.startswith("Iterations:")


def test_evaluate_scientific_expression_rejects_unknown_variable() -> None:
    with pytest.raises(ValueError, match="Scientific mode supports expressions with one variable: x."):
        evaluate_scientific_expression("Integrate", "y + 1", 0.0, 1.0)


def test_evaluate_scientific_display() -> None:
    result_line, info_line = evaluate_scientific_display("Integrate", "x", "0", "2")
    assert result_line.startswith("Integral of x on [0.0, 2.0] = 2")
    assert info_line.startswith("Estimated error:")
