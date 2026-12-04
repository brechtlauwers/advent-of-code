with open("input.txt") as file_in:
    lines = []
    for line in file_in:
        lines.append(line.strip())

count = 0

for barcode in lines:
    letter_amount = len(set(barcode) - set("?"))

    if letter_amount == 1 or letter_amount == 0:
        count += 1
        continue

    done = False

    for size in range(letter_amount, len(barcode) + 1):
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
