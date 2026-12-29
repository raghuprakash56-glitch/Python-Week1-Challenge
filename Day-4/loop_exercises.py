# Day 4 – Five loop exercises

# 1. Print numbers from 1 to 10.
for number in range(1, 11):
    print(number)

# 2. Print even numbers from 2 to 20.
for number in range(2, 21, 2):
    print(number)

# 3. Find the sum of numbers from 1 to n.
n = int(input("Enter n for sum 1 to n: "))
total = 0
for number in range(1, n + 1):
    total += number
print("Sum =", total)

# 4. Display the multiplication table.
n = int(input("Enter a number for its table: "))
for multiplier in range(1, 11):
    print(f"{n} x {multiplier} = {n * multiplier}")

# 5. Count down using while.
count = int(input("Enter countdown start: "))
while count > 0:
    print(count)
    count -= 1
print("Done!")
