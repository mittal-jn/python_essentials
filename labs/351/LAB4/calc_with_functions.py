#Addition
def add(a,b):
    return a + b

#Subtraction
def subtract(a,b):
    return a - b

#Multiplication
def multiply(a,b):
    return a * b

#Division
def divide(a,b):
    return a / b

#calculate two numbers based on operators
def calculate(a,b,op):
    if op == '+':
        return add(a,b)
    elif op == '-':
        return subtract(a,b)
    elif op == '*':
        return multiply(a,b)
    elif op == '/':
        return divide(a,b)
    else:
        return "Invalid operator"

try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    operator = input("Enter operator (+, -, *, /): ")

    result = calculate(num1, num2, operator)

    print("Result:", result)
except ValueError:
    print("Error: Please enter valid integers.")
except ZeroDivisionError:
    print("Error: Cannot divide by zero.")