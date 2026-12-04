import math


def shortest_instruction(barcode, instruction):
    for i in range(len(barcode)):
        instruction.append(barcode[i])
        if matches(barcode, instruction.copy()):
            return len(instruction)


def matches(barcode, instruction):
    for i in range(len(barcode)):
        if barcode[i] == "?":
            continue

        elif instruction[i % len(instruction)] == "?":
            instruction[i % len(instruction)] = barcode[i]

        elif barcode[i] != instruction[i % len(instruction)]:
            return False

    return True


with open("inputs/day4-data.txt", "r") as fp:
    barcodes = [line.strip() for line in fp.readlines()]


instructions = 0
for barcode in barcodes:
    instructions += shortest_instruction(barcode, [])


print(instructions)
