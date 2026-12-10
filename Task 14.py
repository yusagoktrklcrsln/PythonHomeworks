names = set(input().split())

n = int(input())

for i in range(n):
    command = input().split()

    action = command[0]
    name = command[1]

    if action == "ADD":
        names.add(name)

    elif action == "DISCARD":
        names.discard(name)

    elif action == "REMOVE":
        names.remove(name)

    elif action == "HAS":
        print("HAS", name + ":", name in names)

print("Final:", sorted(names))