word = input().strip()
counts = {}
for ch in word:
    if ch != ' ':
        counts[ch] = counts.get(ch, 0) + 1
print(counts)
