try:
    from .input_utils import ask_to_continue, get_number, get_operation
    from .operations import calculate, format_number
except ImportError:
    from input_utils import ask_to_continue, get_number, get_operation
    from operations import calculate, format_number


def display_result(first, second, operation: str, result) -> None:
    print(
        f"Result: {format_number(first)} {operation} "
        f"{format_number(second)} = {format_number(result)}"
    )


def run_calculation() -> None:
    first_number = get_number("Enter the first number: ")
    second_number = get_number("Enter the second number: ")
    operation = get_operation()

    try:
        result = calculate(first_number, second_number, operation)
    except (ZeroDivisionError, OverflowError, ValueError) as error:
        print(f"Error: {error}")
        return
    except Exception as error:
        print(f"Unexpected error: {error}")
        return

    display_result(first_number, second_number, operation, result)


def main() -> None:
    print("Simple CLI Calculator")

    while True:
        run_calculation()
        if not ask_to_continue():
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
