registered = input().lower().split()

n = int(input())

records = []

python = set()
data = set()

for i in range(n):
    topic, name = input().split()

    topic = topic.lower()
    name = name.lower()

    records.append((topic, name))

    if topic == "python":
        python.add(name)

    elif topic == "data":
        data.add(name)

attended = python | data
both = python & data
exactly_one = python ^ data
absent = set(registered) - attended
unexpected = attended - set(registered)

print("Attended:", sorted(attended))
print("Both:", sorted(both))
print("Exactly one:", sorted(exactly_one))
print("Absent:", sorted(absent))
print("Unexpected:", sorted(unexpected))
print("Unique visitors:", len(attended))