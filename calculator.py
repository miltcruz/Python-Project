num1: float = float(input("Enter the first number: "))
operator: str = input("Enter the operation (+, -, *, /): ")
num2: float = float(input("Enter the second number: "))
result: float = 0.0


if operator == "+":
    result = num1 + num2
elif operator == "-":
    result = num1 - num2
elif operator == "*":
    result = num1 * num2
elif operator == "/":
    if num2 != 0:
        result = num1 / num2
    else:
        print("Error: Division by zero is not allowed.")
else:
    print("Error: Invalid operator.")

print(f"{num1} {operator} {num2} = {result}")
