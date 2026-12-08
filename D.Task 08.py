words = input().split()
groups = {}
for w in words:
    groups.setdefault(w[0], []).append(w)
print(groups)