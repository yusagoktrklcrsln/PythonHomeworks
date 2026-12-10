n = int(input())

students = []

for i in range(n):
    name, score = input().split()
    score = int(score)
    students.append((name, score))

passed = []

for name, score in students:
    if score >= 60:
        passed.append(name)

print("Passed:", passed)