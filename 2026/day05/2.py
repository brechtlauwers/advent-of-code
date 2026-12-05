import re
from functools import cache

with open("input.txt") as file_in:
    buttons = []
    for line in file_in:
        buttons = line.strip().split()


@cache
def press_button(current_num, button) -> int:
    if re.search(r"\[\d\]", button):  # [9]
        if current_num == 0:
            return int(button[1])
        else:
            return int(str(current_num) + button[1])
    elif re.search(r"\[\*\d\]", button):  # [*9]
        return current_num * int(button[2])
    elif re.search(r"\[\/\d\]", button):  # [/2]
        if current_num != 0:
            return int(current_num / int(button[2]))
    elif re.search(r"\[\d\-\>\d\]", button):  # [1->9]
        return int(str(current_num).replace(button[1], button[4]))
    elif re.search(r"\[oct\]", button):  # [oct]
        return int(oct(current_num)[2:])
    elif re.search(r"\[bksp\]", button):  # [bksp]
        if current_num < 10:
            return 0
        else:
            return int(str(current_num)[:-1])

    return 0


final_num: set[int] = set()
final_num.add(0)

depth = 15

for i in range(depth):
    new_num = set()

    for num in final_num:
        for button in buttons:
            n = press_button(num, button)
            if n < 10000:
                new_num.add(n)

    final_num = final_num | new_num

print(sum(final_num))
