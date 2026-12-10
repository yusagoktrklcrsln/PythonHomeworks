A = set(input().split())
B = set(input().split())
C = set(input().split())

all_three = sorted(A & B & C)

only_A = sorted(A - B - C)

print("All three:", all_three)
print("Only A:", only_A)