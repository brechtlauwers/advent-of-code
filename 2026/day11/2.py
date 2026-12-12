import portion as P

with open("input.txt") as file_in:
    lines = []
    for line in file_in:
        lines.append(line.strip())


def is_int(s):
    try:
        int(s)
    except ValueError:
        return False
    else:
        return True


def transform(S, a, b):
    # (a * x + b), with x = acc, a = -1 or a = 1
    res = P.empty()
    for i in S:
        if a == 1:
            res |= P.Interval.from_atomic(i.left, i.lower + b, i.upper + b, i.right)
        elif a == -1:
            res |= P.Interval.from_atomic(i.right, b - i.upper, b - i.lower, i.left)
    return res


## TODO, work with python tuples instead of the portion package
p = P.closed(2026, 2026)

for line in lines[::-1]:
    el = line.split()

    if len(el) > 5:
        if el[7] == "<":
            C = P.open(-P.inf, int(el[8]))
        else:
            C = P.open(int(el[8]), P.inf)

        a = 1 if el[3] == "+" else -1
        b = -int(el[4]) if el[3] == "+" else int(el[2])
        branch_true = transform(p, a, b) & C
        branch_false = p - C
        p = branch_true | branch_false
        continue

    if el[3] == "+":
        p = transform(p, 1, -int(el[4]))

    if is_int(el[2]):
        p = transform(p, -1, int(el[2]))

res = 0
for i in p:
    low = int(i.lower) + (1 if i.left == P.OPEN else 0)
    high = int(i.upper) - (1 if i.right == P.OPEN else 0)
    if high >= low:
        res += high - low + 1

print(res)
