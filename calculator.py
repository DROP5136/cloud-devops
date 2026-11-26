"""A small command-line calculator for four basic operations."""

import sys


def main() -> int:
    if len(sys.argv) != 4:
        print("Usage: python calculator.py <add|subtract|multiply|divide> <number> <number>")
        return 2

    choice = sys.argv[1].lower()
    aliases = {
        "+": "add", "-": "subtract", "*": "multiply", "/": "divide",
        "plus": "add", "minus": "subtract", "times": "multiply", "over": "divide",
    }
    operation = aliases.get(choice, choice)
    if operation not in {"add", "subtract", "multiply", "divide"}:
        print("Error: operation must be add, subtract, multiply, or divide.")
        return 2

    try:
        first = float(sys.argv[2])
        second = float(sys.argv[3])
    except ValueError:
        print("Error: both operands must be numbers.")
        return 2

    if operation == "add":
        result = first + second
    elif operation == "subtract":
        result = first - second
    elif operation == "multiply":
        result = first * second
    else:
        if second == 0:
            print("Error: cannot divide by zero.")
            return 2
        result = first / second

    print(f"Result: {result:g}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
