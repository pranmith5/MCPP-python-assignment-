# Simple Calculator

# Addition function
def add(a, b):
    return a + b

# Subtraction function
def subtract(a, b):
    return a - b

# Multiplication function
def multiply(a, b):
    return a * b

# Division function
def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b


# Main calculator menu
while True:

    print("\n--- SIMPLE CALCULATOR ---")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == '5':
        print("Calculator closed.")
        break

    if choice not in ['1', '2', '3', '4']:
        print("Invalid choice!")
        continue

    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if choice == '1':
        print("Result:",add(num1, num2))

    elif choice == '2':
        print("Result:",subtract(num1, num2))

    elif choice == '3':
        print("Result:",multiply(num1, num2))

    elif choice == '4':
        print("Result:",divide(num1, num2))
        