# Task 1: Multiplication table of any number using a for loop

try:
    num = int(input("Enter a number: "))
except ValueError:
    print("Please enter a valid whole number.")
else:
    print(f"\nMultiplication table of {num}")
    print("-" * 28)
    for i in range(1, 11):
        print(f"{num} x {i:2} = {num * i}")
