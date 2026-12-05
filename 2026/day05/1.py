import re
from itertools import product

with open("input.txt") as file_in:
    buttons = []
    for line in file_in:
        buttons = line.strip().split()

perms = product(buttons, repeat=3)
final_num: set[int] = set()

for perm in perms:
    current_num: int = 0

    for button in perm:
        if re.search(r"\[\d\]", button):  # [9]
            if current_num == 0:
                current_num = int(button[1])
            else:
                current_num = int(str(current_num) + button[1])
        elif re.search(r"\[\*\d\]", button):  # [*9]
            current_num = current_num * int(button[2])
        elif re.search(r"\[\/\d\]", button):  # [/2]
            if current_num != 0:
                current_num = int(current_num / int(button[2]))
        elif re.search(r"\[\d\-\>\d\]", button):  # [1->9]
            current_num = int(str(current_num).replace(button[1], button[4]))
        elif re.search(r"\[oct\]", button):  # [oct]
            current_num = int(oct(current_num)[2:])
        elif re.search(r"\[bksp\]", button):  # [bksp]
            if current_num < 10:
                current_num = 0
            else:
                current_num = int(str(current_num)[:-1])

    # print(perm, current_num)
    final_num.add(current_num)

print(sum(final_num))
