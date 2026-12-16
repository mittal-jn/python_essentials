#function for validate age with raise ValueError for invalid age
def validate_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    elif age > 120:
        raise ValueError("Age cannot be greater than 120")
    else:
        return True

age_input = input("Enter your age: ")
try:
    age = int(age_input)
    if validate_age(age):
        print("Age is accepted:", age)
except ValueError as e:
    print("Error:", e)