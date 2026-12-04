import numpy as np
from collections import *

with open("input.txt", "r") as f:
    lines = f.readlines()
    lines = [line.strip() for line in lines]


int_lines = [int(line.strip()) for line in lines]

part1 = 0
part2 = 0

print(part1, part2)