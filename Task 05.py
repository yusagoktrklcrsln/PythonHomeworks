names = input().split()

unique = sorted(set(names))

visits = len(names)
people = len(unique)
extra = visits - people

print("Visits:", visits)
print("People:", people)
print("Extra visits:", extra)
print("Names:", unique)