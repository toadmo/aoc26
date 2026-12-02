import numpy as np
from collections import *

with open("input.txt", "r") as f:
    key = f.read().strip()

data = "roygbv"

part1 = 0
part2 = 0

start = data.index(key[0])

if start == 0:
    part1 += len(data)
else:
    part1 += start

for i in range(len(key) - 1):
    diff = (data.index(key[i+1]) - data.index(key[i])) % (len(data))
    if diff == 0:
        diff = len(data)

    part1 += diff

counts = Counter(key)

# handle rs
if counts['r'] > 0:
    part2 += 6 * counts['r']

prev_key = 'r'

for i in range(len(data) - 1, 0, -1):
    if counts[data[i]] > 0:
        diff = (data.index(data[i]) - data.index(prev_key)) % (len(data))
        part2 += diff

        part2 += (counts[data[i]] - 1) * len(data)

        prev_key = data[i]

print(part1, part2)