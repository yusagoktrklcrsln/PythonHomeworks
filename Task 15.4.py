def is_valid_score(score):
    return 0 <= score <= 100

print(is_valid_score(0))
print(is_valid_score(100))
print(is_valid_score(-1))
print(is_valid_score(101))