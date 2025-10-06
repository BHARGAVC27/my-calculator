"""
Calculator Module - Basic arithmetic operations
Students will extend this with more functions
"""

def add(a, b):
    """Add two numbers together"""
    return a + b

def subtract(a, b):
    """Subtract b from a"""
    return a - b

def multiply(a, b):
    """Multiply two numbers"""
    return a * b
def divide(a, b):
    """Divide a by b"""
    return a / b

# Multiply and divide functions are already implemented above.

def power(a, b):
    """Raise a to the power of b with input validation and logging."""
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Power function requires numeric inputs")
    print(f"Calculating {a} ** {b}")
    result = a ** b
    print(f"Result: {result}")
    return result

def sqrt(a):
    """Calculate the square root of a with input validation and logging."""
    if not isinstance(a, (int, float)):
        raise TypeError("Square root requires a numeric input")
    if a < 0:
        raise ValueError("Cannot take square root of a negative number")
    print(f"Calculating sqrt({a})")
    result = a ** 0.5
    print(f"Result: {result}")
    return result

if __name__ == "__main__":
    print("🧮 Calculator Module")
    print(f"2 + 3 = {add(2, 3)}")
    print(f"5 - 2 = {subtract(5, 2)}")