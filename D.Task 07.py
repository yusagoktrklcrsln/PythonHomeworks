n = int(input())
inv = {}
for _ in range(n):
    name, q = input().split()
    inv[name] = int(q)
for key in list(inv.keys()):
    if inv[key] == 0:
        del inv[key]
print(inv)