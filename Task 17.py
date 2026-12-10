n = int(input())

routes = set()
duplicates = 0

for i in range(n):
    a, b = input().split()

    if a < b:
        route = (a, b)
    else:
        route = (b, a)

    if route in routes:
        duplicates += 1
    else:
        routes.add(route)

print("Routes:", tuple(sorted(routes)))
print("Duplicates:", duplicates)