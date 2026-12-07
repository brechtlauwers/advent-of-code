import networkx as nx
import numpy as np

with open("input.txt") as file_in:
    lines = []
    for line in file_in:
        lines.append(line.strip())

g = nx.Graph()

for conn in lines:
    n1, rest = conn.split("-")
    rest = rest.split(",")

    for n2 in rest:
        g.add_edge(int(n1), int(n2))

corners = []

for n in g.nodes():
    ecc = nx.eccentricity(g, v=n)
    if int(ecc) == 80:  # todo remove this hardcode
        corners.append(n)

side_1 = nx.shortest_path(g, source=corners[0], target=corners[1])
side_len = len(side_1)
grid = np.zeros((side_len, side_len), dtype=int)

cur_duo = (corners[0], corners[1])

for j in range(side_len):
    line = nx.shortest_path(g, cur_duo[0], cur_duo[1])

    for i in range(side_len):
        grid[i, j] = line[i]

    temp = 0
    for e in g.edges(grid[0, j]):
        if j > 0:
            if e[1] not in line and e[1] not in grid[:, j - 1]:
                temp = e[1]
        else:
            if e[1] not in line:
                temp = e[1]

    for e in g.edges(grid[side_len - 1, j]):
        if j > 0:
            if e[1] not in line and e[1] not in grid[:, j - 1]:
                cur_duo = (temp, e[1])
        else:
            if e[1] not in line:
                cur_duo = (temp, e[1])


x1, y1 = np.where(grid == 1)
x2, y2 = np.where(grid == 2)
x3, y3 = np.where(grid == 3)

x1, x2, x3, y1, y2, y3 = (
    int(x1[0]),
    int(x2[0]),
    int(x3[0]),
    int(y1[0]),
    int(y2[0]),
    int(y3[0]),
)

A = np.array([[x1, y1, 1], [x2, y2, 1], [x3, y3, 1]])
B = np.array([[47, 30], [29, 59], [56, 35]])

T = np.linalg.inv(A) @ B

x, y = np.where(grid == 2026)
x, y = int(x[0]), int(y[0])
X = np.array([[x, y, 1]])

print(X @ T)
