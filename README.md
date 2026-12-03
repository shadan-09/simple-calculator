# Simple Calculator (Python)

A command-line calculator built as a Python capstone project. It demonstrates **functions**, **modular code structure**, **custom exceptions**, and **exception handling** (`try / except / else / finally`).

## Features

- Addition, subtraction, multiplication, division, power and modulus
- Input validation: non-numeric input is rejected and re-requested
- Divide-by-zero and modulus-by-zero handled gracefully
- Custom exception class (`CalculatorError`) for invalid operands and unsupported results
- Calculation history for the current session
- Unit tests using Python's built-in `unittest`

## Project Structure

```
simple-calculator/
├── calculator/
│   ├── __init__.py
│   ├── operations.py     # arithmetic functions + custom exception
│   └── cli.py            # menu, input handling, history
├── tests/
│   └── test_operations.py
├── main.py               # entry point
├── .gitignore
└── README.md
```

## How to Run

Requires Python 3.8 or newer. No external libraries needed.

```bash
git clone https://github.com/shadan-09/simple-calculator.git
cd simple-calculator
python main.py
```

## Run the Tests

```bash
python -m unittest discover -v
```

## Sample Session

```
===== Simple Calculator =====
1. Add
2. Subtract
3. Multiply
4. Divide
5. Power
6. Modulus
7. Show history
8. Exit
Choose an option (1-8): 4
Enter first number: 10
Enter second number: 0
Math error: Cannot divide by zero.
------------------------------
```

## Concepts Demonstrated

| Concept | Where |
|---|---|
| Functions with parameters and return values | `calculator/operations.py` |
| Raising exceptions | `divide()`, `modulus()`, `_validate()` |
| Custom exception class | `CalculatorError` |
| `try / except / else / finally` | `run()` in `calculator/cli.py` |
| Handling `ValueError` for bad input | `get_number()` |
| Handling `KeyboardInterrupt` / `EOFError` | `main.py` |
| Dictionary-based dispatch | `OPERATIONS` in `calculator/cli.py` |
| Unit testing | `tests/test_operations.py` |

## Author

**Shadan Badar**, B.Tech CSE, KR Mangalam University
GitHub: [shadan-09](https://github.com/shadan-09)
