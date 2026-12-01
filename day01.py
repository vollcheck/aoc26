from collections import Counter

def sort_dict(d, reverse=False):
    return sorted(d.items(), key=lambda kv: kv[1], reverse=reverse)

with open("01.txt", "r") as f:
    nums = [int(line) for line in f.readlines()]

freqs = Counter(nums)

# part 1
result = 1
for k, _ in sort_dict(freqs, reverse=True)[:3]:
    result *= k

assert result == 164978112
print("part 1:", result)

# part 2
result = 1
for k, _ in sort_dict(freqs, reverse=False)[:3]:
    result *= k
assert result == 115458408
print("part 2:", result)
