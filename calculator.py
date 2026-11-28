def calculate(a, operator, b):
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "/":
        if b == 0:
            return "Division by zero is not possible."
        return a / b
    else:
        return "Unknown operator."

print("updated using fix1 branch")
first = float(input("Enter your first number: "))
operator = input("Enter an operator (+, -, *, /): ")
second = float(input("Enter the second number: "))

print("Result:", calculate(first, operator, second))