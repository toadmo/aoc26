import numpy as np
from collections import *
import itertools

with open("input.txt", "r") as f:
    data = f.read().strip()

instructions = data.split(' ')

def process_instruction(text, instruct):
    instruct = instruct[1:-1]

    if not text:
        try:
            int(instruct)
            return text + instruct
        
        except:
            text = "0"
    
    if "*" in instruct:
        return str(int(text) * int(instruct[1:]))

    if "/" in instruct:
        return str(int(text) // int(instruct[1:]))

    if "->" in instruct:
        start, end  = instruct.split('->')
        text = text.replace(start, end)
        return text

    if "oct" in instruct:
        return str(oct(int(text)))[2:]

    if "bksp" in instruct:
        return text[:-1]

    return text + instruct

part1 = 0
part2 = 0

ins_combos = list(itertools.product(instructions, repeat=3))
seen = set()

for combo in ins_combos:
    txt = ""
    for ins in combo:
        txt = process_instruction(txt, ins)
        

    if txt:
        seen.add(int(txt))
    else:
        seen.add(0)

part1 = sum(seen)

seen2 = set()
seen2.add(0)

frontier = [('0', ins) for ins in instructions]

while frontier:
    
    curr_val, curr_ins = frontier.pop()

    new_val = process_instruction(curr_val, curr_ins)

    if new_val and int(new_val) > 0 and int(new_val) < 10000 and int(new_val) not in seen2:
        seen2.add(int(new_val))
        for ins in instructions:
            frontier.append((new_val, ins))


part2 = sum(seen2)
print(part1, part2)