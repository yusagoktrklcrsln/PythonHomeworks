n = int(input())
students = {}
for _ in range(n):
    sid, name, score = input().split()
    students[sid] = {"name": name, "score": int(score)}

sid, new_score = input().split()
if sid in students:
    students[sid]["score"] = int(new_score)
else:
    print("Unknown ID")

for sid, data in students.items():
    print(sid, data["name"], data["score"])