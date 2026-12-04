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

            row_diff = abs(row1 - row2)
            col_diff = abs(col1 - col2)
            if row_diff == col_diff:
                if (row1, col2) in set_of_trees and (row2, col1) in set_of_trees:
                    squares.add(
                        tuple(
                            sorted(
                                ((row1, col1), (row2, col2), (row1, col2), (row2, col1))
                            )
                        )
                    )

    print(len(squares))
