with open("input.txt") as file_in:
    lines = []
    for line in file_in:
        lines.append(line.strip())
    barcode = "".join(lines)

count = 0

done = False

for size in range(6, len(barcode) + 1):
    if done:
        break

    res = list(size * "?")

    for i in range(len(barcode)):
        idx = i % size
        if barcode[i] != "?" and res[idx] == "?":
            res[idx] = barcode[i]
        elif barcode[i] != "?" and res[idx] != "?" and barcode[i] != res[idx]:
            break

        if i == len(barcode) - 1:
            done = True
            count += size
            break

print(count)
