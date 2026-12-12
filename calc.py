# Program 2: Simple calculator with divide-by-zero check
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
op = input("Enter operator (+, -, *, /): ")

if op == "+":
    print("Answer:", num1 + num2)
elif op == "-":
    print("Answer:", num1 - num2)
elif op == "*":
    print("Answer:", num1 * num2)
elif op == "/":
    if num2 == 0:
        print("Error: Division by zero is not allowed.")
    else:
        print("Answer:", num1 / num2)
else:
    print("Error: Invalid operator. Use +, -, * or /.")
