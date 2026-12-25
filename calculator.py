# calculator.py
# Basic calculator for +, -, *, / with error handling (FR-05)
# AI concept: simple pattern matching using .split()

def parse_expression(text):
    # Expects format like: 12 + 8
    parts = text.split()
    if len(parts) != 3:
        return None

    try:
        num1 = float(parts[0])
        operator = parts[1]
        num2 = float(parts[2])
    except ValueError:
        return None

    if operator not in ["+", "-", "*", "/"]:
        return None

    return num1, operator, num2


def calculate(text):
    parsed = parse_expression(text)
    if parsed is None:
        return "Please type a valid math expression with spaces, like: calculate 12 + 8"

    num1, operator, num2 = parsed

    try:
        if operator == "+":
            result = num1 + num2
        elif operator == "-":
            result = num1 - num2
        elif operator == "*":
            result = num1 * num2
        elif operator == "/":
            result = num1 / num2
    except ZeroDivisionError:
        return "I can't divide by zero - try a different number."

    # Print as int if it's a whole number (e.g. 20 instead of 20.0)
    if result == int(result):
        return f"The result is {int(result)}."
    else:
        return f"The result is {round(result, 4)}."
