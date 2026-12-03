import numpy as np

with open("input.txt") as file_in:
    map = []
    for line in file_in:
        map.append(list(line.strip()))

n = len(map[0])


def check_squares(i, j):
    count = 0

    for x in range(1, n - max(i, j)):
        if map[i + x][j + x] == "#" and map[i + x][j] == "#" and map[i][j + x] == "#":
            count += 1
    return count


count = 0
for i in range(n):
    for j in range(n):
        if map[i][j] == "#":
            count += check_squares(i, j)

print(count)
