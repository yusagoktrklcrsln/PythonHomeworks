name = input()
year = int(input())
city = input()

d = {"name": name, "year": year}
d["year"] += 1
d["city"] = city
print(d)