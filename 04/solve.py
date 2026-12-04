import numpy as np
from collections import *
from itertools import product

with open("input.txt", "r") as f:
    lines = f.readlines()
    lines = [line.strip() for line in lines]


part1 = 0
part2 = 0

letters = "roygbv"

def cmp(key, text):
    for i in range(len(text)):
        if not (key[i % len(key)] == text[i] or text[i] == '?'):
            return False

    return True

def cmp_ind(letter, ind, key_len, text):
    curr_i = ind
    while curr_i < len(text):
        if not (text[curr_i] == letter or text[curr_i] == '?'):
            return False

        curr_i += key_len

    return True

for line in lines:
    found = False
    for cand_len in range(1, len(line) + 1):
        cand_str = "X" * cand_len
        for i in range(0, cand_len):
            for letter in letters:
                if cmp_ind(letter, i, cand_len, line):
                    cand_str = list(cand_str)
                    cand_str[i] = letter
                    cand_str = ''.join(cand_str)
                    break

            if cmp(cand_str, line):
                part1 += cand_len
                found = True
                break

        if found:
            break

    if not found:
        print("failed")

full = ''.join(lines)
found = False
for cand_len in range(1, len(full) + 1):
    cand_str = "X" * cand_len
    for i in range(0, cand_len):
        for letter in letters:
            if cmp_ind(letter, i, cand_len, full):
                cand_str = list(cand_str)
                cand_str[i] = letter
                cand_str = ''.join(cand_str)
                break

        if cmp(cand_str, full):
            part2 = cand_len
            found = True
            break

    if found:
        break

    
            

print(part1, part2)