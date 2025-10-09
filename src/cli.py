"""
Command Line Interface for Calculator
Example: python src/cli.py add 5 3
"""

import sys
import click

from calculator import add, subtract, multiply, divide, power, sqrt


@click.command()
@click.argument("operation")
@click.argument("num1", type=float)
@click.argument("num2", type=float, required=False, nargs=-1)
def calculate(operation, num1, num2):
    """Simple calculator CLI"""
    try:
        # num2 is a tuple if provided, else empty tuple
        if num2:
            num2 = float(num2[0])
        else:
            num2 = None

        if operation == "add":
            result = add(num1, num2)
        elif operation == "subtract":
            result = subtract(num1, num2)
        else:
            click.echo(f"Unknown operation: {operation}")
            sys.exit(1)
        # Format result nicely
        if result == int(result):
            click.echo(int(result))
        else:
            click.echo(f"{result:.2f}")
    except ValueError as e:
        click.echo(f"Error: {e}")
        sys.exit(1)
    except Exception as e:
        click.echo(f"Unexpected error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    calculate()
