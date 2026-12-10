names = input().split()

unique = []
seen = set()

for name in names:
    if name not in seen:
        unique.append(name)
        seen.add(name)

print("Unique:", unique)
print("Original:", names)