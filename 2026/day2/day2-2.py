from collections import Counter

with open("inputs/day2-data.txt", "r") as fp:
    instructions = [line.strip() for line in fp.readlines()]

    counts = Counter(instructions[0])

    new_instructions = []
    new_instructions.extend("r" * counts["r"])
    new_instructions.extend("v" * counts["v"])
    new_instructions.extend("b" * counts["b"])
    new_instructions.extend("g" * counts["g"])
    new_instructions.extend("y" * counts["y"])
    new_instructions.extend("o" * counts["o"])

    pattern = "roygbv" * len(new_instructions)

    pos = "r"
    i = 0
    prev = 0
    total = 0
    for instruction in new_instructions:
        if pattern[i] == instruction:
            i += 1
        while pattern[i] != instruction:
            i += 1
        total += i - prev
        prev = i

    print(total)