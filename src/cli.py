"""
Command Line Interface for Calculator
Example: python src/cli.py add 5 3
"""

from __future__ import annotations

import sys
from typing import Callable
import click

try:  # Support running as script (python src/cli.py)
    from calculator import add, subtract, multiply, divide, power
except ImportError:  # Or as module (python -m src.cli)
    from src.calculator import add, subtract, multiply, divide, power


@click.command()
@click.argument("operation")
@click.argument("num1", type=float)
@click.argument("num2", type=float, required=False)
def calculate(operation: str, num1: float, num2: float | None = None) -> None:
    """Simple calculator CLI"""
    try:
        operations: dict[str, tuple[Callable[..., float | int], bool]] = {
            "add": (add, True),
            "subtract": (subtract, True),
            "multiply": (multiply, True),
            "divide": (divide, True),
            "power": (power, True),
        }

        entry = operations.get(operation)
        if entry is None:
            click.echo(f"Unknown operation: {operation}")
            sys.exit(1)

        func, needs_two = entry
        if needs_two and num2 is None:
            click.echo(
                f"Unexpected error: {operation.capitalize()} requires two numbers"
            )
            sys.exit(1)

        # Compute the result
        result = func(num1, num2) if needs_two else func(num1)

        # Format result nicely
        if isinstance(result, float) and result.is_integer():
            click.echo(int(result))
        else:
            click.echo(f"{result:.2f}" if isinstance(result, float) else result)
    except ValueError as e:  # Domain errors (e.g., sqrt negative, etc.)
        click.echo(f"Error: {e}")
        sys.exit(1)
    except (TypeError, ZeroDivisionError) as e:  # Input/type arithmetic errors
        click.echo(f"Unexpected error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    calculate()  # pylint: disable=no-value-for-parameter
