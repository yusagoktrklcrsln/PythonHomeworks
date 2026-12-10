A = set(input().split())
B = set(input().split())

print("Either:", sorted(A | B))
print("Both:", sorted(A & B))
print("A only:", sorted(A - B))
print("B only:", sorted(B - A))
print("Exactly one:", sorted(A ^ B))