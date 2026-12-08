points = {"Ann": 12, "Bob": 8, "Cy": 12}
print(list(points.keys()))
print(sum(points.values()))
for k, v in points.items():
    if v >= 10:
        print(k, v)