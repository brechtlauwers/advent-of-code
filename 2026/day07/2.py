import numpy as np

with open("input.txt") as file_in:
    lines = []
    for line in file_in:
        lines.append(line.strip())

ref_dict = dict()

i = 0
for line in lines:
    l = line.split()

    if l[0] + "x" not in ref_dict:
        ref_dict[l[0] + "x"] = i
        ref_dict[l[0] + "y"] = i + 1
        i += 2

    if l[2] == "at":
        continue

    elif l[3] == "from":
        if l[4] + "x" not in ref_dict:
            ref_dict[l[4] + "x"] = i
            ref_dict[l[4] + "y"] = i + 1
            i += 2

    else:
        if l[3] + "x" not in ref_dict:
            ref_dict[l[3] + "x"] = i
            ref_dict[l[3] + "y"] = i + 1
            i += 2
        if l[5] + "x" not in ref_dict:
            ref_dict[l[5] + "x"] = i
            ref_dict[l[5] + "y"] = i + 1
            i += 2

A = np.zeros((len(lines) * 2, len(ref_dict)))
Y = np.zeros(len(lines) * 2)

# Parsing
for i, line in enumerate(lines):
    l = line.split()

    # Coords given
    if l[2] == "at":
        x, y = l[3].split(",")
        x, y = int(x), int(y)
        letter_x, letter_y = l[0] + "x", l[0] + "y"

        A[i * 2, ref_dict[letter_x]] = 1
        A[i * 2 + 1, ref_dict[letter_y]] = 1
        Y[i * 2] = x
        Y[i * 2 + 1] = y

    # Distance from coord
    elif l[3] == "from":
        x, y = l[2].split(",")
        x, y = int(x), int(y)
        letter1_x, letter1_y = l[0] + "x", l[0] + "y"
        letter2_x, letter2_y = l[4] + "x", l[4] + "y"

        if letter2_x not in ref_dict:
            continue

        A[i * 2, ref_dict[letter1_x]] = 1
        A[i * 2, ref_dict[letter2_x]] = -1
        A[i * 2 + 1, ref_dict[letter1_y]] = 1
        A[i * 2 + 1, ref_dict[letter2_y]] = -1
        Y[i * 2] = x
        Y[i * 2 + 1] = y

    # Between 2 coords
    else:
        res_x, res_y = l[0] + "x", l[0] + "y"
        letter1_x, letter1_y = l[3] + "x", l[3] + "y"
        letter2_x, letter2_y = l[5] + "x", l[5] + "y"

        if letter1_x not in ref_dict or letter2_x not in ref_dict:
            continue

        A[i * 2, ref_dict[letter1_x]] = 1
        A[i * 2, ref_dict[letter2_x]] = 1
        A[i * 2, ref_dict[res_x]] = -2
        A[i * 2 + 1, ref_dict[letter1_y]] = 1
        A[i * 2 + 1, ref_dict[letter2_y]] = 1
        A[i * 2 + 1, ref_dict[res_y]] = -2

        Y[i * 2] = 0
        Y[i * 2 + 1] = 0

res = np.linalg.lstsq(A, Y)

print(int(res[0][ref_dict["Xx"]]))
print(int(res[0][ref_dict["Xy"]]))
