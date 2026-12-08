n = int(input())
courses = {}
for _ in range(n):
    course, student, score = input().split()
    courses.setdefault(course, []).append(int(score))
for course, lst in courses.items():
    print(course, len(lst), f"{sum(lst) / len(lst):.1f}")