with open("input.txt") as file_in:
    equations = []
    for line in file_in:
        el = line.strip().split()
        C = None

        if len(el) > 5:
            if el[7] == "<":
                C = (float("-inf"), int(el[8]) - 1)
            else:
                C = (int(el[8]) + 1, float("inf"))

        a = 1 if el[3] == "+" else -1
        b = -int(el[4]) if el[3] == "+" else int(el[2])

        equations.append((a, b, C))


def transform(intervals, a, b):
    # (a * x + b), with x = acc, a = -1 or a = 1
    res = []
    for low, high in intervals:
        if a == 1:
            res.append((low + b, high + b))
        elif a == -1:
            res.append((b - high, b - low))
    return res


def intersect(intervals, cond):
    c_low, c_high = cond
    res = []

    for low, high in intervals:
        new_low = max(low, c_low)
        new_high = min(high, c_high)
        if new_low <= new_high:
            res.append((new_low, new_high))
    return res


def difference(intervals, cond):
    c_low, c_high = cond
    res = []
    for low, high in intervals:
        if high < c_low or low > c_high:
            res.append((low, high))
        else:
            if low < c_low:
                res.append((low, c_low - 1))
            if high > c_high:
                res.append((c_high + 1, high))
    return res


def merge(intervals):
    if not intervals:
        return []
    intervals.sort()
    merged = [intervals[0]]
    for low, high in intervals[1:]:
        prev_low, prev_high = merged[-1]
        if low <= prev_high + 1:
            merged[-1] = (prev_low, max(prev_high, high))
        else:
            merged.append((low, high))
    return merged


p = [(2026, 2026)]

for a, b, C in reversed(equations):
    if C is not None:
        branch_true = intersect(transform(p, a, b), C)
        branch_false = difference(p, C)
        p = merge(branch_true + branch_false)
    else:
        p = transform(p, a, b)

res = sum(high - low + 1 for low, high in p)
print(res)
