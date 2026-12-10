students = {'Mia': [80, 100], 'Leo': [], 'Zoe': [70]}
total = 0
count = 0
for name, scores in students.items():
    if scores:
        print(name, f"{sum(scores) / len(scores):.1f}")
        total += sum(scores)
        count += len(scores)
    else:
        print(name, 'No grades')
if count:
    print(f"overall {total / count:.1f}")
