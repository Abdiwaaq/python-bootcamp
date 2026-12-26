student_scores = input("Enter list of student scores: ").split()
for n in range(0, len(student_scores)):
    student_scores[n] = int(student_scores[n])

print(student_scores)

maximum_score = student_scores[0]
for score in student_scores:
    if score > maximum_score:
        maximum_score = score

print(f"The maximum score is {maximum_score}.")