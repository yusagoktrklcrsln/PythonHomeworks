n = int(input())

if n == 0:
    print("No records")
else:
    best_name = ""
    best_score = -1

    for i in range(n):
        name, score = input().split()
        score = int(score)

        if score > best_score:
            best_name = name
            best_score = score

    print("Best:", best_name, best_score)