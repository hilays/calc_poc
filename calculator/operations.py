from decimal import Decimal, MAX_EMAX, MIN_EMIN, localcontext

type Number = Decimal | complex


def is_integer_decimal(value: Decimal) -> bool:
    return value == value.to_integral_value()


def to_complex(value: Number) -> complex:
    if isinstance(value, complex):
        return value
    return complex(float(value))


def simplify_complex_result(value: complex) -> Number:
    real_part = 0.0 if abs(value.real) < 1e-12 else value.real
    imaginary_part = 0.0 if abs(value.imag) < 1e-12 else value.imag
    simplified_value = complex(real_part, imaginary_part)

    if imaginary_part == 0.0:
        return Decimal(str(real_part))
    return simplified_value


def calculate_complex(first: Number, second: Number, operation: str) -> Number:
    first_complex = to_complex(first)
    second_complex = to_complex(second)

    if operation == "+":
        return simplify_complex_result(first_complex + second_complex)
    if operation == "-":
        return simplify_complex_result(first_complex - second_complex)
    if operation == "*":
        return simplify_complex_result(first_complex * second_complex)
    if second_complex == 0:
        raise ZeroDivisionError("Division by zero is not allowed.")
    return simplify_complex_result(first_complex / second_complex)


def calculate_decimal_power(first: Decimal, second: Decimal) -> Number:
    if is_integer_decimal(second):
        with localcontext() as context:
            context.prec = 50
            context.Emax = MAX_EMAX
            context.Emin = MIN_EMIN
            return first**int(second)

    if first < 0:
        return simplify_complex_result(complex(float(first)) ** complex(float(second)))

    result = float(first) ** float(second)
    if result == float("inf"):
        raise OverflowError("Result is too large.")
    return Decimal(str(result))


def calculate(first: Number, second: Number, operation: str) -> Number:
    if isinstance(first, complex) or isinstance(second, complex):
        if operation == "^":
            try:
                return simplify_complex_result(to_complex(first) ** to_complex(second))
            except OverflowError as error:
                raise OverflowError("Result is too large.") from error
        return calculate_complex(first, second, operation)

    if operation == "+":
        return first + second
    if operation == "-":
        return first - second
    if operation == "*":
        return first * second
    if operation == "/":
        if second == 0:
            raise ZeroDivisionError("Division by zero is not allowed.")
        return first / second
    if operation == "^":
        return calculate_decimal_power(first, second)
    raise ValueError("Invalid operation.")


def format_decimal(value: Decimal) -> str:
    try:
        normalized = value.normalize()
    except ArithmeticError:
        return str(value)
    plain_text = format(normalized, "f")

    if "E" in str(normalized) or len(plain_text) > 30:
        return str(normalized)

    if "." in plain_text:
        return plain_text.rstrip("0").rstrip(".")
    return plain_text


def format_complex(value: complex) -> str:
    real_part = format_decimal(Decimal(str(value.real)))
    imaginary_value = abs(value.imag)
    imaginary_part = format_decimal(Decimal(str(imaginary_value)))
    sign = "+" if value.imag >= 0 else "-"
    return f"{real_part}{sign}{imaginary_part}j"


def format_number(value: Number) -> str:
    if isinstance(value, complex):
        return format_complex(value)
    return format_decimal(value)
