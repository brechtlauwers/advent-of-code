from collections import Counter

import numpy as np

with open("input.txt") as file_in:
    lines = []
    for line in file_in:
        lines = list(line.strip())

color_map = {
    "r": {"r": 6, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5},
    "o": {"r": 5, "o": 6, "y": 1, "g": 2, "b": 3, "v": 4},
    "y": {"r": 4, "o": 5, "y": 6, "g": 1, "b": 2, "v": 3},
    "g": {"r": 3, "o": 4, "y": 5, "g": 6, "b": 1, "v": 2},
    "b": {"r": 2, "o": 3, "y": 4, "g": 5, "b": 6, "v": 1},
    "v": {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6},
}

count = 0
sorted_str = "r"
letter_dict = Counter(lines)

for letter in ["r", "v", "b", "g", "y", "o"]:
    if letter_dict[letter]:
        sorted_str += letter_dict[letter] * letter

for i in range(len(sorted_str) - 1):
    count += color_map[sorted_str[i]][sorted_str[i + 1]]

print(count)
