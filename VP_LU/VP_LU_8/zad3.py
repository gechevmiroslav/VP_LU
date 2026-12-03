def triangle(a, h):
    return a * h / 2

def square(a):
    return a * a

def rectangle(a, b):
    return a * b

def rhombus(a, h):
    return a * h

def trapezoid(a, b, h):
    return (a + b) * h / 2

print("Choose a figure:")
print("1 - Triangle")
print("2 - Square")
print("3 - Rectangle")
print("4 - Rhombus")
print("5 - Trapezoid")
choice = int(input("Enter your choice: "))

try:
    if choice == 1:
        a = float(input("Enter base: "))
        h = float(input("Enter height: "))
        print("Area:", triangle(a, h))

    elif choice == 2:
        a = float(input("Enter side: "))
        print("Area:", square(a))

    elif choice == 3:
        a = float(input("Enter length: "))
        b = float(input("Enter width: "))
        print("Area:", rectangle(a, b))

    elif choice == 4:
        a = float(input("Enter side: "))
        h = float(input("Enter height: "))
        print("Area:", rhombus(a, h))

    elif choice == 5:
        a = float(input("Enter first base: "))
        b = float(input("Enter second base: "))
        h = float(input("Enter height: "))
        print("Area:", trapezoid(a, b, h))

    else:
        print("Invalid choice.")

except ValueError:
    print("Invalid input.")