import numpy as np

with open("test_input.txt") as file_in:
    lines = []
    for line in file_in:
        lines.append(list(line.strip()))


# res is 4 element list [U, R, D, L]: 0 -> free, 1 -> connection, 2 -> block
def get_char(res):
    if not res:
        return

    U, R, D, L = res

    if sum(res) == 0:
        return "."

    if (U == 1 and D == 1) or (L == 2 and R == 2):
        return "|"

    if (L == 1 and R == 1) or (U == 2 and D == 2):
        return "-"

    if (R == 1 and D == 1) or (U == 2 and L == 2):
        return "F"

    if (L == 1 and D == 1) or (U == 2 and R == 2):
        return "7"

    if (U == 1 and R == 1) or (L == 2 and D == 2):
        return "L"

    if (U == 1 and L == 1) or (R == 2 and D == 2):
        return "J"

    return "."


def check_location(A, i, j):
    up, right, down, left = (i - 1, j), (i, j + 1), (i + 1, j), (i, j - 1)
    side_len = A.shape[0]

    # [U, R, D, L]: 0 -> free, 1 -> connection, 2 -> block
    res = [0, 0, 0, 0]

    if A[i, j] != ".":
        return

    if up[0] < 0:
        res[0] = 2
    else:
        if A[up] == ".":
            res[0] = 0
        elif A[up] == "#" or A[up] == "-" or A[up] == "L" or A[up] == "J":
            res[0] = 2
        else:
            res[0] = 1

    if right[1] >= side_len:
        res[1] = 2
    else:
        if A[right] == ".":
            res[1] = 0
        elif A[right] == "#" or A[right] == "|" or A[right] == "F" or A[right] == "L":
            res[1] = 2
        else:
            res[1] = 1

    if down[0] >= side_len:
        res[2] = 2
    else:
        if A[down] == ".":
            res[2] = 0
        elif A[down] == "#" or A[down] == "-" or A[down] == "F" or A[down] == "7":
            res[2] = 2
        else:
            res[2] = 1

    if left[1] < 0:
        res[3] = 2
    else:
        if A[left] == ".":
            res[3] = 0
        elif A[left] == "#" or A[left] == "|" or A[left] == "7" or A[left] == "J":
            res[3] = 2
        else:
            res[3] = 1

    return get_char(res)


final_A = np.array(lines)
side_len = final_A.shape[0]
A = np.zeros((side_len, side_len))

while not np.array_equiv(A, final_A):
    A = final_A.copy()

    for i in range(side_len):
        for j in range(side_len):
            char = check_location(A, i, j)

            if char:
                final_A[i, j] = char

# ---------------------------------------------------
## PART 2
done = False

while not done:
    



# ---------------------------------------------------
time_dict = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

res = 0
for i in range(side_len):
    for j in range(side_len):
        if A[i, j] == "#" or A[i, j] == ".":
            continue

        pos_fac = 1 + i + j * 1000
        res += time_dict[A[i, j]] * pos_fac

print(res)
