from collections import Counter

with open("inputs/day1-data.txt", "r") as fp:
    lines = [line.strip() for line in fp.readlines()]
    c = Counter(lines)

    counts = []
    for num, count in c.items():
        counts.append((int(count), int(num)))

    counts.sort()

    print(counts[-1][1] * counts[-2][1] * counts[-3][1])