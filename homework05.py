class_roster = ["Alice", "Bob", "Charlie", "Diana"]

class_roster.append("Eve")
class_roster.insert(1, "Frank")

class_roster.remove("Eve")
removed_student = class_roster.pop()

print("Removed student:", removed_student)
print("Current class roster:", class_roster)

student_info = ("Alice", 20, "computer Science", 3.75)
print(type(student_info))

print("Student name:", student_info[0])
print("Student major:", student_info[2])

name, age, major, gpa = student_info
print("This is the age variable output:", age)
print((f"{name} is {age} years old, majoring in {major} with a GPA of {gpa}"))

student_record = {
    "name": "Alice",
    "age": 20,
    "major": "Computer Science",
    "gpa": 3.75
}
print(type(student_record))

print("Student name:", student_record["name"])

student_profile = {
    "name": "Xavier",
    "age": 19,
    "major": "Computer Science",
    "favorite_subject": "English",
    "hometown": "Burlington",
    "graduation_year": 2027
}
print(student_profile)