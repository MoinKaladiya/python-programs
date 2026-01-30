print("Calculator Menu ")
print("Available Operations:")
print(" +  for Addition")
print(" -  for Subtraction")
print(" * for Multiplication")
print(" /  for Division")

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

operator = input("Enter operator (+, -, *, /): ")

if operator == '+':
    result = num1 + num2
    print("Result:", result)

elif operator == '-':
    result = num1 - num2
    print("Result:", result)

elif operator == '*':
    result = num1 * num2
    print("Result:", result)

elif operator == '/':
    if num2 != 0:
        result = num1 / num2
        print("Result:", result)
    else:
        print("Error: Cannot divide by Zero")

else:
    print("Invalid operator! Please select +, -, *, or /")