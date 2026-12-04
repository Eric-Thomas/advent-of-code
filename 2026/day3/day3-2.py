with open("inputs/day3-data.txt", "r") as fp:
    trees = []
    grid = [line.strip() for line in fp.readlines()]
    ROWS = len(grid)
    COLS = len(grid[0])
    for row in range(ROWS):
        for col in range(COLS):
            if grid[row][col] == "#":
                trees.append((row, col))

    set_of_trees = set(trees)

    squares = set()
    for i in range(len(trees)):
        for j in range(i + 1, len(trees)):
            row1, col1 = trees[i]
            row2, col2 = trees[j]

            dx = col2 - col1
            dy = row1 - row2

            if (row1 + dx, col1 + dy) in set_of_trees and (row1 - (dy - dx), col1 + (dy + dx)) in set_of_trees:
                squares.add(
                    tuple(sorted([trees[i], trees[j], (row1 + dx, col1 + dy), (row1 - (dy - dx), col1 + (dy + dx))]))
                )

    print(len(squares))
