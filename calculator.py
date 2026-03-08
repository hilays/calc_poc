def get_number(prompt: str) -> float:
    while True:
        raw_value = input(prompt).strip()
        try:
            return float(raw_value)
        except ValueError:
            print("Invalid number. Please enter a valid numeric value.")


def get_operation() -> str:
    valid_operations = {"+", "-", "*", "/"}
    while True:
        operation = input("Enter an operation (+, -, *, /): ").strip()
        if operation in valid_operations:
            return operation
        print("Invalid operation. Please choose one of: +, -, *, /.")


def calculate(first: float, second: float, operation: str) -> float:
    if operation == "+":
        return first + second
    if operation == "-":
        return first - second
    if operation == "*":
        return first * second
    if second == 0:
        raise ZeroDivisionError("Division by zero is not allowed.")
    return first / second


def format_number(value: float) -> str:
    if value.is_integer():
        return str(int(value))
    return str(value)


def main() -> None:
    print("Simple CLI Calculator (old version)")
    first_number = get_number("Enter the first number: ")
    second_number = get_number("Enter the second number: ")
    operation = get_operation()

    try:
        result = calculate(first_number, second_number, operation)
    except ZeroDivisionError as error:
        print(error)
        return

    print(
        f"Result: {format_number(first_number)} {operation} "
        f"{format_number(second_number)} = {format_number(result)}"
    )


if __name__ == "__main__":
    main()
