#-----------------------------------------------------------------------------
#Project: Python Calculator
#Student:Faidat Sanni 
#Date: 26/11/2025
#Description: A simple calculator that performs basic arithmetic operations.
#-----------------------------------------------------------------------------

def add(x, y):
    """Add two numbers."""
    return x + y
def subtract(x, y):
    """Subtract two numbers."""
    return x - y    
def multiply(x, y):
    """Multiply two numbers."""
    return x * y
def divide(x, y):
    """Divide two numbers."""
    if y == 0:
        return "Cannot divide by zero."
    return x / y
def power(x, y):
    """Raise x to the power of y."""
    return x ** y
def menu():
    print("------Python Calculator------")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Power")
    print("6. Exit")
    print("-----------------------------")
while True:
    menu()
    choice = input("Select an operation (1-6): ")
    if choice == '6':
        print("Exiting the calculator. Goodbye!")
        break
    if choice not in ['1', '2', '3', '4', '5']:
        print("Invalid choice. Please select a valid operation.")
        continue
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("Invalid input. Please enter numeric values.")
        continue
    if choice == '1':
        result = add(num1, num2)
    elif choice == '2':
        result = subtract(num1, num2)
    elif choice == '3':
        result = multiply(num1, num2)
    elif choice == '4':
        result = divide(num1, num2)
    elif choice == '5':
        result = power(num1, num2)
    print(f"The result is: {result}")
    