# Day 4 – Five conditional exercises

# 1. Check positive, negative, or zero.
number = float(input("1) Enter a number: "))
if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")

# 2. Check even or odd.
number = int(input("2) Enter an integer: "))
print("Even" if number % 2 == 0 else "Odd")

# 3. Find the larger of two numbers.
a = float(input("3) Enter first number: "))
b = float(input("Enter second number: "))
if a > b:
    print("Larger number:", a)
elif b > a:
    print("Larger number:", b)
else:
    print("Both numbers are equal")

# 4. Check whether age is 18 or above.
age = int(input("4) Enter age: "))
if age >= 18:
    print("Age is 18 or above")
else:
    print("Age is below 18")

# 5. Assign a grade from a mark out of 100.
mark = float(input("5) Enter mark (0–100): "))
if mark < 0 or mark > 100:
    print("Invalid mark")
elif mark >= 90:
    print("Grade: A")
elif mark >= 75:
    print("Grade: B")
elif mark >= 60:
    print("Grade: C")
elif mark >= 40:
    print("Grade: D")
else:
    print("Grade: F")
