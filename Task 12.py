n = int(input())
numbers = input().split()
target = int(input())

numbers = tuple(int(x) for x in numbers)

print("Ends:", numbers[0], numbers[-1])
print("Middle:", numbers[1:-1])
print("Count:", numbers.count(target))

if target in numbers:
    print("First index:", numbers.index(target))
else:
    print("First index:", -1)

print("Original:", numbers)