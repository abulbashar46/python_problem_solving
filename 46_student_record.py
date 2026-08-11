# Student Record System -

# Store:
# Name
# Age
# Subjects (List)
# Marks (Dictionary)

# Print:
# Average Marks
# Highest Marks
# Lowest Marks

student = {
    "Name" : "Abul Bashar",
    "age" : 20,
    "subject" : ["Maths", "Science", "Python"],
    "marks" : {
        "Maths" : 90,
        "Science" : 78,
        "Python" : 99
    }

}

average_marks = sum(student["marks"].values()) / len(student["marks"])
highest_marks = max(student["marks"].values())
lowest_marks = min(student["marks"].values())

# print(f"The Average of your marks is : {average_marks}, \nand your highest marks is : {highest_marks}, \nand your lowest marks is : {lowest_marks}")

for subject, marks in student["marks"].items():
    if marks == highest_marks:
        highest_subject = subject

    elif marks == lowest_marks:
        lowest_subject = subject

print(f"The Average of your marks is: {average_marks}")
print(f"You got highest marks in {highest_subject}: {highest_marks}")
print(f"You got lowest marks in {lowest_subject}: {lowest_marks}") 
