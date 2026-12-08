import numpy as np
from collections import *

with open("input.txt", "r") as f:
    lines = f.readlines()

part1 = 0
part2 = 0

def default():
    return ()

instructions = defaultdict(default)
locs = defaultdict(default)

full_instructions = []

for line in lines:
    data = line.strip().split(' ')
    src = data[0]

    if 'at' in data:
        x, y = data[-1].split(',')
        locs[src] = (int(x), int(y))

    elif 'from' in data:
        x, y = data[2].split(',')
        instructions[src] = ('from', data[-1], (int(x), int(y)))
        full_instructions.append((src, ('from', data[-1], (int(x), int(y)))))

    elif 'between' in data:
        instructions[src] = ('between', data[-1], data[-3])
        full_instructions.append((src, ('between', data[-1], data[-3])))


    else:
        print("Invalid instruction")


def process_instruction(src):
    if locs[src]:
        return locs[src]

    ins = instructions[src]
    
    if 'from' in ins:       
        x_from, y_from = process_instruction(ins[1])
        
        loc = (x_from + ins[-1][0], y_from + ins[-1][1])
        locs[src] = loc
        
        return loc

    elif 'between' in ins:
        x_1, y_1 = process_instruction(ins[1])
        x_2, y_2 = process_instruction(ins[2])

        loc = ((x_1 + x_2) // 2, (y_1 + y_2) // 2)
        locs[src] = loc
        
        return loc

    else:
        print("Invalid instruction!")

fixed_locs = dict(locs)

shovel = process_instruction("SHOVEL")

part1 = str(shovel[0]) + ',' + str(shovel[1])

names = set(fixed_locs)
for src, ins in full_instructions:

    names.update((src, ins[1]))

    if ins[0] == "between":
        names.add(ins[2])

col = {name: i for i, name in enumerate(sorted(names))}

A = np.zeros((len(fixed_locs) + len(full_instructions), len(col)))
B = np.zeros((A.shape[0], 2))

for row, (src, point) in enumerate(fixed_locs.items()):

    A[row, col[src]] = 1
    B[row] = point

for row, (src, ins) in enumerate(full_instructions, start=len(fixed_locs)):
    
    if ins[0] == "from":

        _, base, offset = ins
        A[row, col[src]] += 1
        A[row, col[base]] -= 1
        B[row] = offset

    else:

        _, left, right = ins
        A[row, col[src]] += 2
        A[row, col[left]] -= 1
        A[row, col[right]] -= 1

target = np.zeros(len(col))
target[col["X"]] = 1

weights = np.linalg.lstsq(A.T, target, rcond=None)[0]

point = weights @ B
rounded = np.rint(point)

part2 = ",".join(str(int(value)) for value in rounded)

print(part1, part2)

# X -> NP -> WTRPVS -> GVT -> DMQ
# -> HHCJS and GS