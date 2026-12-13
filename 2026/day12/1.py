import numpy as np

with open("test_input.txt") as file_in:
    lines = []
    rooms = dict()
    room = ""

    for line in file_in:
        if line.startswith("Room"):
            if lines:
                mid = len(lines) // 2
                r1 = np.array([list(l) for l in lines[:mid]])
                r2 = np.array([list(l) for l in lines[mid:]])
                rooms[room] = (r1, r2)
            room = line.strip().split()[1][1]
            lines = []

        else:
            if line.strip():
                lines.append(line.strip())

    mid = len(lines) // 2
    r1 = np.array([list(l) for l in lines[:mid]])
    r2 = np.array([list(l) for l in lines[mid:]])
    rooms[room] = (r1, r2)


current_map = rooms["T"][0]
room_size = current_map.shape[0]

for _ in range(8):
    map_len = current_map.shape[0]
    new_map = np.full((map_len * room_size, map_len * room_size), ".", dtype=str)

    for i in range(map_len):
        for j in range(map_len):
            cell = current_map[i, j]
            if cell in rooms:
                sub_room = rooms[cell][0]
                new_map[
                    i * room_size : (i + 1) * room_size,
                    j * room_size : (j + 1) * room_size,
                ] = sub_room

    current_map = new_map

print(current_map.size())
