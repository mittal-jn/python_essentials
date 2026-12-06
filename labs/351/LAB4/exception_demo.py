def safe_divide(a, b):
	if b == 0:
		raise ValueError("Cannot divide by zero")
	return a / b

#try/exceptblock to handle the exception
try:
    result = safe_divide(10, 0)
    print(f"Result: {result}")
except ValueError as e:
    print(f"Error: {e}")

finally:
    print("Division operation completed")

#catching generic exception
try:
    int("not a number")
except Exception as e:
    print(f"An unexpected error occurred: {e}")