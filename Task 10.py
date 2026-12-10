n = int(input())

seats = set()
repeated = set()

for i in range(n):
    row, seat = input().split()

    booking = (int(row), int(seat))

    if booking in seats:
        repeated.add(booking)
    else:
        seats.add(booking)

print("Unique seats:", len(seats))
print("Repeated:", sorted(repeated))
print("Extra bookings:", n - len(seats))