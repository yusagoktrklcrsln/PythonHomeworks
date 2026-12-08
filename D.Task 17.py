n = int(input())
grades = {}
for _ in range(n):
    parts = input().split()
    grades[parts[0]] = [int(x) for x in parts[1:]]

for name, g in grades.items():
    if g:
        print(name, max(g))
    else:
        print(name, "No grades")