n = int(input())
cities = {}
for _ in range(n):
    person, city = input().split()
    if city not in cities:
        cities[city] = []
    cities[city].append(person)
print(cities)