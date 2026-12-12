from collections import deque

import numpy as np

maps = []
map = []

with open("input.txt") as file_in:
    for line in file_in:
        if line == "\n":
            maps.append(np.array(map))
            map = []
        else:
            map.append(list(line.strip()))
    maps.append(np.array(map))


def find_robots(m):
    i, j = np.where(m == "@")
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


res = 1

for map in maps:
    robots = find_robots(map)
    map_res = 0
    for robot in robots:
        path = bfs(map, robot)
        if path:
            map_res += len(path) - 1

    res *= map_res

print(res)
