n = int(input())

students = []

for i in range(n):
    name, score = input().split()
    score = int(score)
    students.append((name, score))

top_score = students[0][1]

for name, score in students:
    if score > top_score:
        top_score = score

top_students = []

for name, score in students:
    if score == top_score:
        top_students.append(name)

print("Top score:", top_score)
print("Top students:", top_students)