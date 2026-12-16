#import module from package
from mypackage import utilities

greeting = utilities.greet("Mittal")
print(greeting)

factorial_result = utilities.calculate_factorial(5)
print(f"Factorial of 5 is: {factorial_result}")