try:
    from sympy import E, I, pi
    from sympy import log as sympy_log
    from sympy import nsimplify, sympify
    from sympy.core.evalf import PrecisionExhausted
    from sympy.core.expr import Expr
    from sympy.printing import sstr
except ImportError:
    E = I = pi = None
    Expr = object
    PrecisionExhausted = RuntimeError
    nsimplify = None
    sympify = None
    sstr = None
    sympy_log = None


ALLOWED_NAMES = {
    "e": E,
    "E": E,
    "i": I,
    "I": I,
    "j": I,
    "pi": pi,
    "log": sympy_log,
    "ln": sympy_log,
}


def ensure_sympy_installed() -> None:
    if sympify is None:
        raise RuntimeError("SymPy is not installed. Run: python -m pip install sympy")


def normalize_expression(expression: str) -> str:
    return expression.strip().replace("^", "**")


def parse_symbolic_expression(expression: str) -> Expr:
    ensure_sympy_installed()

    normalized = normalize_expression(expression)
    if not normalized:
        raise ValueError("Enter an expression.")

    try:
        parsed = sympify(normalized, locals=ALLOWED_NAMES, evaluate=True)
    except Exception as error:
        raise ValueError("Invalid expression.") from error
    return parsed


def evaluate_symbolic_expression(expression: str) -> tuple[str, str]:
    parsed = parse_symbolic_expression(expression)
    exact_result = nsimplify(parsed)

    try:
        approx_result = exact_result.evalf(20)
    except (TypeError, ValueError, PrecisionExhausted):
        approx_result = exact_result

    return format_symbolic_value(exact_result), format_symbolic_value(approx_result)


def format_symbolic_value(value: Expr) -> str:
    ensure_sympy_installed()
    return sstr(value)
