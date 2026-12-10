groups = {}
for w in input().split():
    n = len(w)
    if n not in groups:
        groups[n] = []
    groups[n].append(w)
print(groups)
