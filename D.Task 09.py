n = int(input())
records = []
for _ in range(n):
    name, score = input().split()
    records.append({"name": name, "score": int(score)})
count = 0
for r in records:
    if r["score"] >= 60:
        print(r["name"])
        count += 1
print(count)