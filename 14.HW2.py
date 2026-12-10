points = {
    "Ann": 12,
    "Bob": 8,
    "Cy": 15
}

total = 0

for name, score in points.items():
    total += score

print("Total:", total)

for name, score in points.items():
    if score > 10:
        print(name)