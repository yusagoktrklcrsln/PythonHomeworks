x, y, dx, dy = input().split()

x = int(x)
y = int(y)
dx = int(dx)
dy = int(dy)

original = (x, y)
moved = (x + dx, y + dy)

print("Original:", original)
print("Moved:", moved)