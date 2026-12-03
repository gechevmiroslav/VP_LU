import math
try:
    number = int(input("Enter a positive integer: "))
    if number < 0:
        raise ValueError
    print("Square root:", math.sqrt(number))

except ValueError:
    print("Invalid Number")

finally:
    print("Good Bye")