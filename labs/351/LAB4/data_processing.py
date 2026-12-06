def get_average_grade(grade_tuple):
    total = 0
    try:
        for grade in grade_tuple:
            total += grade
        average = total / len(grade_tuple)
        return average
    except ZeroDivisionError:
        return 0
    

course_grades={"Math": (85, 90, 78), "Science": (92, 88, 95), "History": (80, 85, 82), "Art": ()}

try: 
    for course, grade_tuple in course_grades.items():
        average = get_average_grade(grade_tuple)
        print(f"The average grade for {course} is: {average:.2f}")
except Exception as e:
        print(f"An error occurred: {e}")