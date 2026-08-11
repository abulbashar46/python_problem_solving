# Find Student with Highest Marks

student_dictionary = {
    "student_1" : 95,
    "student_2" : 87,
    "student_3" : 51,
    "student_4" : 41
}

highest_student = max(student_dictionary, key=student_dictionary.get)

print(f"{highest_student} has got the highest marks : {student_dictionary[highest_student]}")