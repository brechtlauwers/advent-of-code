import numpy as np

with open("input.txt") as file_in:
    lines = []
    for line in file_in:
        lines.append(line.strip())


res = dict()

# Parsing
for _ in range(20):
    for line in lines:
        l = line.split()

        # Coords given
        if l[2] == "at":
            x, y = l[3].split(",")
            res[l[0]] = (int(x), int(y))

        # Distance from coord
        elif l[3] == "from":
            if l[4] in res:
                x_line, y_line = l[2].split(",")
                res[l[0]] = (
                    int(x_line) + int(res[l[4]][0]),
                    int(y_line) + int(res[l[4]][1]),
                )

        # Between 2 coords
        else:
            if l[3] in res and l[5] in res:
                x1, y1 = res[l[3]]
                x2, y2 = res[l[5]]
                x1, x2, y1, y2 = int(x1), int(x2), int(y1), int(y2)
                res[l[0]] = (((x1 + x2) / 2), (y1 + y2) / 2)

print(res["SHOVEL"])
