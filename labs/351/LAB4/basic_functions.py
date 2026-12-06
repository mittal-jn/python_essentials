#print greetings
def greet_user(name1):
   
    if name1 == "" :
        print("Hello! Welcome!")
    else:
        print(f"Hello, {name1}! Welcome!")
name=input("Enter your name:").strip()
greet_user(name)

#Add and return
def add_num(a, b):
    return a + b

result= add_num(5,6)
print(result)

#Even or not
def is_even(num):
    if num % 2 == 0:
        return (f"The number {num} is even : True")
    else:
        return (f"The number {num} is odd : False")

res=is_even(7)
print(res)