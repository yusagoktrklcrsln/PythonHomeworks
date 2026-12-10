guests = set(input().split())

new_name = input()
guests.add(new_name)

add_names = input().split()

for name in add_names:
    guests.add(name)

discard_name = input()
guests.discard(discard_name)

remove_name = input()
guests.remove(remove_name)

print("Guests:", sorted(guests))