#tuple months
months = ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December")

print(months[0])
print(months[-1])

try:
    months[0]= "NewMonth" 
except:
    print("Tuples are immutable, error: <error_message>")

students= {
    "John": 85,
    "Jane": 90,
    "Bob": 78
}
students["Alice"] = 95
print(students)

#updated grade
students["Bob"] = 82
print(students)

#loop for print students and grades
for students, grade in students.items():
    print(f"{students}: {grade}")
