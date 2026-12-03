"""Entry point: run with `python main.py`."""
from calculator.cli import run

if __name__ == "__main__":
    try:
        run()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram interrupted. Exiting.")
