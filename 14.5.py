words = input().split()
counts = {}
for w in words:
    counts[w] = counts.get(w, 0) + 1

if not counts:
    print('No words')
else:
    best, best_n = None, 0
    for w, n in counts.items():
        if n > best_n:        # strict >, so ties keep the first
            best, best_n = w, n
    print(best, best_n)
