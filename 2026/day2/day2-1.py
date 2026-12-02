with open("inputs/day2-data.txt", "r") as fp:
    instructions = [line.strip() for line in fp.readlines()]


    pattern = "roygbv" * len(instructions[0])

    pos = "r"
    i = 0
    prev = 0
    total = 0
    for instruction in instructions[0]:
        if pattern[i] == instruction:
            i += 1
        while pattern[i] != instruction:
            i += 1
        total += i - prev
        prev = i

    print(total)