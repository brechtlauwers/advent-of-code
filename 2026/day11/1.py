import numpy as np

with open("input.txt") as file_in:
    lines = []
    for line in file_in:
        lines.append(line.strip())


def is_int(s):
    try:
        int(s)
    except ValueError:
        return False
    else:
        return True


acc = 2026

for line in lines:
    el = line.split()
    if len(el) > 5:
        if el[7] == "<":
            if not acc < int(el[8]):
                continue
        else:
            if not acc > int(el[8]):
                continue

    if el[3] == "+":
        acc += int(el[4])
        continue

    if is_int(el[2]):
        acc = int(el[2]) - acc

    if is_int(el[4]):
        acc -= int(el[4])

print(acc)
