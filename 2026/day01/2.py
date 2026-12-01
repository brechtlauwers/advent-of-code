import math
from collections import Counter
from operator import mul

import numpy as np

with open("input.txt") as file_in:
    lines = []
    for line in file_in:
        lines.append(int(line.strip()))

top3_dict = Counter(lines).most_common()[-3:]
top3 = [x[0] for x in top3_dict]

print(math.prod(top3))
