from operations.addition import add
from operations.subtraction import subtract
from operations.multiplication import multiply
from operations.division import divide

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Choose operation: +, -, *, /")
operation = input("Enter operation: ")

try:
    if operation == "+":
        print("Result:", add(a, b))

    elif operation == "-":
        print("Result:", subtract(a, b))

    elif operation == "*":
        print("Result:", multiply(a, b))

    elif operation == "/":
        print("Result:", divide(a, b))

    else:
        print("Invalid operation.")

except ZeroDivisionError:
    print("Cannot divide by zero.")

except ValueError:
    print("Invalid input.")