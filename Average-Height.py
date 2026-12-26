student_heights = input("Enter list of students heights ").split()
for n in range(0, len(student_heights)):
    student_heights[n] = int(student_heights[n])
print(student_heights)

sum = 0
total = 0

for student in student_heights:
    sum += student
    total += 1

average = round(sum/total)
print(f"The average height of students is {average}.")