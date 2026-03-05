"""
calculator.py - A simple command-line Python calculator.

Supported operations: addition, subtraction, multiplication, division,
floor division, modulo, and exponentiation.
"""


def add(a: float, b: float) -> float:
    """Return the sum of a and b."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Return the difference of a and b."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Return the product of a and b."""
    return a * b


def divide(a: float, b: float) -> float:
    """Return the quotient of a divided by b. Raises ValueError on division by zero."""
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b


def floor_divide(a: float, b: float) -> float:
    """Return the floor division of a by b. Raises ValueError on division by zero."""
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a // b


def modulo(a: float, b: float) -> float:
    """Return a modulo b. Raises ValueError if b is zero."""
    if b == 0:
        raise ValueError("Cannot mod by zero.")
    return a % b


def power(a: float, b: float) -> float:
    """Return a raised to the power of b."""
    return a ** b


OPERATIONS: dict[str, callable] = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
    "//": floor_divide,
    "%": modulo,
    "**": power,
}

MENU = """
=== Python Calculator ===
Supported operators: +  -  *  /  //  %  **
Type 'quit' or 'exit' to close.
"""


def get_number(prompt: str) -> float:
    """Prompt the user for a numeric value, re-prompting on invalid input."""
    while True:
        raw = input(prompt).strip()
        try:
            return float(raw)
        except ValueError:
            print(f"  Invalid number '{raw}'. Please try again.")


def get_operator(prompt: str) -> str:
    """Prompt the user for a valid operator, re-prompting on invalid input."""
    while True:
        op = input(prompt).strip()
        if op in OPERATIONS:
            return op
        print(f"  Unknown operator '{op}'. Choose from: {', '.join(OPERATIONS)}")


def run_calculator() -> None:
    """Main REPL loop for the calculator."""
    print(MENU)
    while True:
        # Allow the user to exit at the first prompt
        raw = input("Enter first number (or 'quit'): ").strip().lower()
        if raw in ("quit", "exit"):
            print("Goodbye!")
            break

        try:
            a = float(raw)
        except ValueError:
            print(f"  Invalid number '{raw}'. Please try again.\n")
            continue

        op = get_operator("Enter operator (+  -  *  /  //  %  **): ")
        b = get_number("Enter second number: ")

        try:
            result = OPERATIONS[op](a, b)
            # Display integers without trailing .0
            if isinstance(result, float) and result.is_integer():
                print(f"  Result: {a} {op} {b} = {int(result)}\n")
            else:
                print(f"  Result: {a} {op} {b} = {result}\n")
        except ValueError as exc:
            print(f"  Error: {exc}\n")


if __name__ == "__main__":
    run_calculator()
