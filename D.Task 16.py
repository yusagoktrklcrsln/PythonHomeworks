a = {"pen": 2, "book": 1}
b = {"book": 3, "bag": 5}

c = a.copy()
for key, value in b.items():
    c[key] = c.get(key, 0) + value

print(c)
print(a)
print(b)