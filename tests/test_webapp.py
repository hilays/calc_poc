from calculator.webapp import (
    run_basic_calculation,
    run_scientific_calculation,
    run_symbolic_calculation,
)


def test_run_basic_calculation() -> None:
    payload = run_basic_calculation("2", "3", "+")
    assert payload["result"] == "2 + 3 = 5"


def test_run_symbolic_calculation() -> None:
    payload = run_symbolic_calculation("sqrt(16)")
    assert payload["result"] == "sqrt(16) = 4"
    assert payload["details"] == "4.0000000000000000000"


def test_run_scientific_calculation() -> None:
    payload = run_scientific_calculation("Root", "x**2 - 2", "1", "2")
    assert payload["result"].startswith("Root of x**2 - 2 on [1.0, 2.0] = 1.414213562")
    assert payload["details"].startswith("Iterations:")
