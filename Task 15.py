a = set(input().lower().split())
b = set(input().lower().split())

common = sorted(a & b)

if len(a | b) == 0:
    overlap = 100.0
else:
    overlap = len(a & b) / len(a | b) * 100

print("Common:", common)
print("Overlap:", round(overlap, 1), "%")