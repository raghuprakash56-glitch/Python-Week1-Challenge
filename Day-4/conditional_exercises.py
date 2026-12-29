# Day 4 – Five conditional exercises

# 1. Check whether a number is positive, negative, or zero.
number = float(input("1) Enter a number: "))
if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")

# 2. Check whether a number is even or odd.
number = int(input("2) Enter an integer: "))
if number % 2 == 0:
    print("Even")
else:
    print("Odd")

# 3. Find the larger of two numbers.
first = float(input("3) Enter first number: "))
second = float(input("Enter second number: "))
if first > second:
    print("Larger number:", first)
elif second > first:
    print("Larger number:", second)
else:
    print("Both numbers are equal")

# 4. Check whether a person is 18 or older.
age = int(input("4) Enter age: "))
if age >= 18:
    print("18 or above")
else:
    print("Below 18")

# 5. Assign a grade for a mark out of 100.
mark = float(input("5) Enter mark (0–100): "))
if mark < 0 or mark > 100:
    print("Invalid mark")
elif mark >= 90:
    print("Grade A")
elif mark >= 75:
    print("Grade B")
elif mark >= 60:
    print("Grade C")
elif mark >= 40:
    print("Grade D")
else:
    print("Grade F")
