# Name: Ankit Raj
# ERP: RU-25-10216
# Unit: 2
# Question Number: 2.3

import math


class NegativeSqrtError(Exception):
    pass


history = []


def calculate(expression, a, b=None):
    if expression == "add":
        return a + b
    if expression == "subtract":
        return a - b
    if expression == "multiply":
        return a * b
    if expression == "divide":
        return a / b
    if expression == "power":
        return a ** b
    if expression == "sqrt":
        if a < 0:
            raise NegativeSqrtError("Square root of a negative number is not real.")
        return math.sqrt(a)
    if expression == "log":
        if a <= 0:
            raise ValueError("Logarithm requires a positive number.")
        return math.log(a)
    if expression == "sin":
        return math.sin(math.radians(a))
    if expression == "cos":
        return math.cos(math.radians(a))
    if expression == "tan":
        return math.tan(math.radians(a))
    raise ValueError("Unknown operation.")


while True:
    print("\n--- SCIENTIFIC CALCULATOR ---")
    print("Operations: add, subtract, multiply, divide, power, sqrt, log, sin, cos, tan")
    print("Type history to view calculations or exit to quit.")
    operation = input("Enter operation: ").strip().lower()

    if operation == "exit":
        break
    if operation == "history":
        for item in history:
            print(item)
        continue

    try:
        if operation in {"sqrt", "log", "sin", "cos", "tan"}:
            first = float(input("Enter number: "))
            result = calculate(operation, first)
            record = f"{operation}({first}) = {result}"
        else:
            first = float(input("Enter first number: "))
            second = float(input("Enter second number: "))
            result = calculate(operation, first, second)
            record = f"{first} {operation} {second} = {result}"
    except (ValueError, ZeroDivisionError, OverflowError, NegativeSqrtError) as error:
        print("Calculation error:", error)
    else:
        print("Result:", result)
        history.append(record)
    finally:
        print("Audit status: calculation attempt completed.")

print("\nValid calculation history:")
for item in history:
    print(item)
