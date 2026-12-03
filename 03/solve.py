import numpy as np
from collections import *

with open("input.txt", "r") as f:
    lines = f.readlines()

grid = []

for line in lines:
    curr_line = [char for char in line.strip()]
    grid.append(curr_line)

grid = np.array(grid)
starts = np.where(grid == '#')

max_w = len(grid[0])
max_h = len(grid)

part1 = 0
part2 = 0

seen = set()

for i in range(len(starts[0])):
    x_0 = starts[1][i]
    y_0 = starts[0][i]
    curr_x = x_0 + 1
    curr_y = y_0 + 1

    while (curr_x < max_w) and (curr_y < max_h):
        if (grid[curr_y, curr_x] == '#' and
            grid[curr_y, x_0] == '#' and
            grid[y_0, curr_x] == '#'):
            part1 += 1

        curr_x += 1
        curr_y += 1

    for j in range(i + 1, len(starts[0])):
        new_x = starts[1][j]
        new_y = starts[0][j]

        y_diff = new_y - y_0
        x_diff = new_x - x_0

        corners = sorted([
            (x_0, y_0),
            (new_x, new_y),
            (x_0 - y_diff, y_0 + x_diff),
            (new_x - y_diff, new_y + x_diff)
        ])

        if tuple(corners) in seen:
            continue

        failed = False

        for x, y in corners:
            if (x < 0 or x >= max_w or y < 0 or y >= max_h) or grid[y, x] != '#':
                failed = True
                break

        if not failed:
            seen.add(tuple(corners))
            part2 += 1

print(part1, part2)