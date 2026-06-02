import math

# Returns the sum of a and b
def add(a, b):
    return a + b

# Returns the difference of a and b
def subtract(a, b):
    return a - b

# Returns the product of a and b
def multiply(a, b):
    return a * b

# Divides a by b, raises ValueError if b is zero
def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

# Returns a raised to the power of exp
def power(base, exp):
    return base ** exp

# Returns the square root of n, raises ValueError if n is negative
def square_root(n):
    if n < 0:
        raise ValueError("Cannot take square root of a negative number")
    return math.sqrt(n)

# Returns what percentage value is of total
def percentage(value, total):
    if total == 0:
        raise ValueError("Total cannot be zero")
    return (value / total) * 100


if __name__ == "__main__":
    print("=== Simple Calculator ===")
    print(f"add(10, 5)           = {add(10, 5)}")
    print(f"subtract(10, 5)      = {subtract(10, 5)}")
    print(f"multiply(6, 7)       = {multiply(6, 7)}")
    print(f"divide(15, 3)        = {divide(15, 3)}")
    print(f"power(2, 8)          = {power(2, 8)}")
    print(f"square_root(144)     = {square_root(144)}")
    print(f"percentage(45, 200)  = {percentage(45, 200)}%")