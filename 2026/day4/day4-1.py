import math


def shortest_instruction(barcode, instruction):
    n = len(instruction)
    if n > 0:
        repeated_instruction = (instruction * math.ceil(len(barcode) / len(instruction)))
        if matches(barcode, repeated_instruction):
            return len(instruction)


    if barcode[n] != "?":
        instruction += barcode[n]
        return shortest_instruction(barcode, instruction)

    min_instruction = float("inf")
    for color in COLORS:
        min_instruction = min(min_instruction, shortest_instruction(barcode, instruction + color))

    return min_instruction


def matches(barcode, instruction):
    for i in range(len(barcode)):
        if barcode[i] == "?":
            continue

        if barcode[i] != instruction[i]:
            return False

    return True


with open("inputs/day4-data.txt", "r") as fp:
    barcodes = [line.strip() for line in fp.readlines()]

COLORS = ['r', 'o', 'y', 'g', 'b', 'v']

instructions = 0
for barcode in barcodes:
    instructions += shortest_instruction(barcode, "")


print(instructions)