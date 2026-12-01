from collections import Counter

with open("in/01.txt", "r") as f:
    nums = [int(line) for line in f.readlines()]

freqs = Counter(nums)

N = 3
# part 1
result = 1
for k, _ in freqs.most_common(N):
    result *= k

assert result == 164978112
print("part 1:", result)

# part 2
result = 1
for k, _ in freqs.most_common()[:-N-1:-1]:  # hack for three least common
    result *= k
assert result == 115458408
print("part 2:", result)
