name = input()
course = input()
score = int(input())
student_record = (name, course, score)
unpacked_name, unpacked_course, unpacked_score = student_record
print(f"Name: {unpacked_name}")
print(f"Course: {unpacked_course}")
print(f"Score: {unpacked_score}")
