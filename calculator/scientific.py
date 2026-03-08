import math

try:
    from scipy.integrate import quad
    from scipy.optimize import root_scalar
except ImportError:
    quad = None
    root_scalar = None

try:
    from sympy import lambdify, symbols
except ImportError:
    lambdify = None
    symbols = None

try:
    from .symbolic import parse_symbolic_expression
except ImportError:
    from symbolic import parse_symbolic_expression


def ensure_scipy_installed() -> None:
    if quad is None or root_scalar is None or lambdify is None or symbols is None:
        raise RuntimeError("SciPy is not installed. Run: python -m pip install scipy")


def compile_real_function(expression: str):
    ensure_scipy_installed()

    parsed = parse_symbolic_expression(expression)
    variable = symbols("x")

    if parsed.free_symbols and parsed.free_symbols != {variable}:
        raise ValueError("Scientific mode supports expressions with one variable: x.")

    compiled = lambdify(variable, parsed, modules=["scipy", "math"])

    def wrapped(value: float) -> float:
        result = compiled(value)
        numeric = float(result)
        if not math.isfinite(numeric):
            raise ValueError("Function returned a non-finite value.")
        return numeric

    return wrapped


def integrate_expression(expression: str, start: float, end: float) -> tuple[str, str]:
    function = compile_real_function(expression)
    result, estimated_error = quad(function, start, end)
    return (
        f"Integral of {expression} on [{start}, {end}] = {result:.15g}",
        f"Estimated error: {estimated_error:.3e}",
    )


def find_root_for_expression(expression: str, start: float, end: float) -> tuple[str, str]:
    function = compile_real_function(expression)

    solution = root_scalar(function, bracket=[start, end], method="brentq")
    if not solution.converged:
        raise ValueError("Root search did not converge.")

    return (
        f"Root of {expression} on [{start}, {end}] = {solution.root:.15g}",
        f"Iterations: {solution.iterations}",
    )


def evaluate_scientific_expression(task: str, expression: str, start: float, end: float) -> tuple[str, str]:
    if task == "Integrate":
        return integrate_expression(expression, start, end)
    if task == "Root":
        return find_root_for_expression(expression, start, end)
    raise ValueError("Invalid scientific task.")
