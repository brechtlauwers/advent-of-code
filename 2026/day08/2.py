import numpy as np

with open("test_input.txt") as file_in:
    lines = []
    for line in file_in:
        lines.append(line.strip())

seed = lines[0].split()[1]
pass_start = int(lines[1].split()[2]) + 100000000000000
pass_len = int(lines[2].split()[2])
min_seed_len = pass_start + pass_len

step = 1

while len(seed) < min_seed_len:
    # print(seed)
    part = seed[step - 1 : step + step - 1]
    seed += part[::-1]
    step += 1

print(seed[pass_start - 1 : pass_start - 1 + pass_len])
