import heapq
from collections import deque
from types import new_class

import numpy as np

maps = []
map = []

with open("test_input.txt") as file_in:
    for line in file_in:
        if line == "\n":
            maps.append(np.array(map))
            map = []
        else:
            map.append(list(line.strip()))
    maps.append(np.array(map))


def find_symbols(m, sym):
    i, j = np.where(m == sym)
    i, j = [int(x) for x in i], [int(x) for x in j]
    return tuple(zip(i, j))


def bfs(map, start):
    q = deque()
    q.append(start)
    parent = {start: None}

    while q:
        cur = q.pop()
        i, j = cur

        if map[cur] == "S":
            path = []
            while cur is not None:
                path.append(cur)
                cur = parent[cur]
            path.reverse()
            return path

        # Up, Right, Down, Left
        directions = [(i - 1, j), (i, j + 1), (i + 1, j), (i, j - 1)]

        for next in directions:
            if map[next] != "#":
                if next not in parent:
                    parent[next] = cur
                    q.append(next)


class Node:
    def __init__(self):
        self.parent_i = 0
        self.parent_j = 0
        self.f = float("inf")
        self.g = float("inf")
        self.h = 0


def calc_heur(pos, dest):
    # Manhatten distance as heuristic
    return abs(pos[0] - dest[0]) + abs(pos[1] - dest[1])


def trace_path(cell_details, dest):
    path = []
    row, col = dest

    while not (
        cell_details[row][col].parent_i == row
        and cell_details[row][col].parent_j == col
    ):
        path.append((row, col))
        new_row = cell_details[row][col].parent_i
        new_col = cell_details[row][col].parent_j
        row, col = new_row, new_col

    path.append((row, col))
    path.reverse()
    return path


def a_star(map, start, end):
    cell_details = [[Node() for _ in range(map.shape[1])] for _ in range(map.shape[0])]
    closed_list = [[False for _ in range(map.shape[1])] for _ in range(map.shape[0])]
    open_list = []

    i, j = start

    cell_details[i][j].f = 0
    cell_details[i][j].g = 0
    cell_details[i][j].h = 0
    cell_details[i][j].parent_i = i
    cell_details[i][j].parent_j = j

    heapq.heappush(open_list, (0.0, i, j))

    while open_list:
        _, i, j = heapq.heappop(open_list)

        if closed_list[i][j]:
            continue

        closed_list[i][j] = True

        directions = [(i - 1, j), (i, j + 1), (i + 1, j), (i, j - 1)]
        for next in directions:
            if map[next] == "#":
                continue

            new_i, new_j = next

            if next == end:
                cell_details[new_i][new_j].parent_i = i
                cell_details[new_i][new_j].parent_j = j
                return trace_path(cell_details, end)

            g_new = cell_details[i][j].g + 1.0
            h_new = calc_heur(next, end)
            f_new = g_new + h_new

            if cell_details[new_i][new_j].f > f_new:
                cell_details[new_i][new_j].f = f_new
                cell_details[new_i][new_j].g = g_new
                cell_details[new_i][new_j].h = h_new

                cell_details[new_i][new_j].parent_i = i
                cell_details[new_i][new_j].parent_j = j

                heapq.heappush(open_list, (f_new, new_i, new_j))


res = 1

for map in maps:
    starts = find_symbols(map, "@")
    ends = find_symbols(map, "S")
    map_res = 0
    for start, end in zip(starts, ends):
        path = a_star(map, start, end)
        print(len(path) - 1)


print(res)
