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