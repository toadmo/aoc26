import numpy as np
from collections import *

with open("input.txt", "r") as f:
    lines = f.readlines()

part1 = 1
part2 = 1

nums = []

int_lines = [int(line.strip()) for line in lines]

top3 = Counter(int_lines).most_common(3)
bot3 = Counter(int_lines).most_common()[-3:]

for val, ct in top3:
    part1 *= val

for val, ct in bot3:
    part2 *= val

print(part1, part2)