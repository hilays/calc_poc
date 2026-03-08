from decimal import Decimal, InvalidOperation
import math

type Number = Decimal | complex


def is_finite_complex(value: complex) -> bool:
    return math.isfinite(value.real) and math.isfinite(value.imag)


def parse_number(raw_value: str) -> Number:
    normalized = raw_value.strip().lower().replace("i", "j")

    try:
        value = Decimal(normalized)
        if not value.is_finite():
            raise ValueError
        return value
    except InvalidOperation:
        pass

    try:
        value = complex(normalized)
    except ValueError as error:
        raise ValueError("Invalid number. Please enter a valid number.") from error

    if not is_finite_complex(value):
        raise ValueError("Invalid number. Please enter a valid number.")
    return value


def get_number(prompt: str) -> Number:
    while True:
        raw_value = input(prompt).strip()
        try:
            return parse_number(raw_value)
        except ValueError:
            print("Invalid number. Enter a real number, scientific notation, or complex value.")


def get_operation() -> str:
    valid_operations = {"+", "-", "*", "/", "^"}
    while True:
        operation = input("Enter an operation (+, -, *, /, ^): ").strip()
        if operation in valid_operations:
            return operation
        print("Invalid operation. Please choose one of: +, -, *, /, ^.")


def ask_to_continue() -> bool:
    while True:
        answer = input("Do you want to perform another calculation? (y/n): ").strip().lower()
        if answer in {"y", "yes"}:
            return True
        if answer in {"n", "no"}:
            return False
        print("Invalid choice. Please enter y or n.")
