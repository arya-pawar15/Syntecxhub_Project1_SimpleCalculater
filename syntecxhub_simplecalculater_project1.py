# Simple Command-Line Calculator in Python

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero"
    return a / b


def calculate(num1, operator, num2):
    if operator == "+":
        return add(num1, num2)

    elif operator == "-":
        return subtract(num1, num2)

    elif operator == "*":
        return multiply(num1, num2)

    elif operator == "/":
        return divide(num1, num2)

    else:
        return "Invalid operator"


def get_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Please enter a valid number.")


def clear():
    print("\nCalculator cleared.\n")


def menu():
    while True:
        print("\n===== SIMPLE CALCULATOR =====")
        print("1. Perform Calculation")
        print("2. Clear")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            num1 = get_number("Enter first number: ")
            operator = input("Enter operator (+, -, *, /): ")
            num2 = get_number("Enter second number: ")

            result = calculate(num1, operator, num2)
            print("Result =", result)

        elif choice == "2":
            clear()

        elif choice == "3":
            print("Exiting calculator...")
            break

        else:
            print("Invalid choice. Try again.")


# Run the calculator
menu()