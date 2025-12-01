import argparse

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b

def main():
    parser = argparse.ArgumentParser(description="A simple command-line calculator.")
    parser.add_argument("num1", type=float, help="The first number.")
    parser.add_argument("operation", type=str, choices=['+', '-', '*', '/'], help="The operation to perform (+, -, *, /).")
    parser.add_argument("num2", type=float, help="The second number.")

    args = parser.parse_args()

    operations = {
        '+': add,
        '-': subtract,
        '*': multiply,
        '/': divide,
    }

    try:
        operation_func = operations[args.operation]
        result = operation_func(args.num1, args.num2)
        print(f"Result: {result}")
    except ValueError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
