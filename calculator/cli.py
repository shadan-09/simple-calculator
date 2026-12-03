"""Command-line interface for the calculator."""
from .operations import (
    CalculatorError, add, subtract, multiply, divide, power, modulus,
)

OPERATIONS = {
    "1": ("Add", "+", add),
    "2": ("Subtract", "-", subtract),
    "3": ("Multiply", "*", multiply),
    "4": ("Divide", "/", divide),
    "5": ("Power", "**", power),
    "6": ("Modulus", "%", modulus),
}


def show_menu():
    print("\n===== Simple Calculator =====")
    for key, (name, _, _) in OPERATIONS.items():
        print(f"{key}. {name}")
    print("7. Show history")
    print("8. Exit")


def get_number(prompt):
    """Keep asking until the user enters a valid number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a numeric value.")


def show_history(history):
    if not history:
        print("No calculations yet.")
        return
    print("\n--- History ---")
    for i, entry in enumerate(history, start=1):
        print(f"{i}. {entry}")


def run():
    history = []
    while True:
        show_menu()
        choice = input("Choose an option (1-8): ").strip()

        if choice == "8":
            print("Goodbye!")
            break
        if choice == "7":
            show_history(history)
            continue
        if choice not in OPERATIONS:
            print("Invalid choice. Please select 1-8.")
            continue

        _, symbol, func = OPERATIONS[choice]
        a = get_number("Enter first number: ")
        b = get_number("Enter second number: ")

        try:
            result = func(a, b)
        except ZeroDivisionError as e:
            print(f"Math error: {e}")
        except CalculatorError as e:
            print(f"Calculator error: {e}")
        except Exception as e:  # last-resort safety net
            print(f"Unexpected error: {e}")
        else:
            record = f"{a} {symbol} {b} = {result}"
            history.append(record)
            print(f"Result: {record}")
        finally:
            print("-" * 30)
