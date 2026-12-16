#Built in modules are the modules that come pre-installed with Python.
import math, random, platform 

#generate the randome number between 1 and 100
rand_num=random.randint(1, 100)
print("Random Number :",rand_num)

#Calculate the Square root of the number
#explain syntax in comment
# math.sqrt() calculates the square root of a number
sqrt_num=math.sqrt(rand_num)

# math.floor() rounds down to the nearest integer
print("Square Root (Floor):", math.floor(sqrt_num))

#Retrieve the system os name and python version
print("Operating System Name:", platform.system())
print("Python Version:", platform.python_version())