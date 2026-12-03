import numpy as np

with open("input.txt") as file_in:
    map = []
    for line in file_in:
        map.append(list(line.strip()))

n = len(map[0])


def check_rotated_squares(i, j, side_len):
    count = 0

    for x in range(side_len * 60):
        if i + side_len + x >= n:
            continue
        if j - x < 0:
            continue
        if j + side_len >= n:
            continue

        if (
            map[i + x][j + side_len] == "#"
            and map[i + side_len + x][j + side_len - x] == "#"
            and map[i + side_len][j - x] == "#"
        ):
            count += 1
        # print(
        #     x,
        #     (i, j),
        #     (i + x, j + side_len),
        #     (i + side_len + x, j + side_len - x),
        #     (i + side_len, j - x),
        # )
    return count


def check_squares(i, j):
    count = 0

    for side_len in range(1, n):
        count += check_rotated_squares(i, j, side_len)

    return count


count = 0
for i in range(n):
    for j in range(n):
        if map[i][j] == "#":
            count += check_squares(i, j)

print(count)
