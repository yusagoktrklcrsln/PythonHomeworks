required = set(input().lower().split())
student = set(input().lower().split())

missing = sorted(required - student)
extra = sorted(student - required)

ready = required.issubset(student)

print("Ready:", ready)
print("Missing:", missing)
print("Extra:", extra)