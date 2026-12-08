import math

with open("input.txt") as file_in:
    lines = []
    for line in file_in:
        lines.append(line.strip())

seed = lines[0].split()[1]
pass_start = int(lines[1].split()[2]) + 100000000000000
pass_len = int(lines[2].split()[2])
min_seed_len = pass_start + pass_len


# get final letter from seed index i recursively
def get_letter(i):
    if i <= len(seed):
        return seed[i - 1]

    after_seed_i = i - len(seed)
    step_N = math.ceil((-1 + math.sqrt(1 + 8 * after_seed_i)) / 2)
    max_N_i = ((step_N * step_N + step_N) / 2) + len(seed)
    new_i = (max_N_i + 1) - i + (step_N - 1)

    return get_letter(int(new_i))


res = ""
for i in range(pass_len):
    res += get_letter(pass_start + i)

print(res)
