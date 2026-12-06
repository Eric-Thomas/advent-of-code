import math
from collections import defaultdict

with open("inputs/day6-data.txt", "r") as fp:
    lines = [line.strip() for line in fp.readlines()]

    graph = defaultdict(list)

    for line in lines:
        start_node = line[:line.index("-")]
        other_nodes = line[line.index("-") + 1:].split(",")
        for node in other_nodes:
            graph[start_node].append(node)
            graph[node].append(start_node)

    top_left = None

    for node, neighbors in graph.items():
        if len(neighbors) == 2:
            top_left = node
            break

    n = int(math.sqrt(len(graph)))
    untangled = [[None for _ in range(n)] for _ in range(n)]

    visited = set()
    current_node = None
    for i in range(n):
        for j in range(n):
            if i == 0 and j == 0:
                untangled[i][j] = top_left
                current_node = top_left
                visited.add(current_node)
                continue

            # First row we know all nodes on the edge have
            # 3 nodes and corner has 2 nodes
            if i == 0:
                for neighbor in graph[current_node]:
                    if neighbor in visited:
                        continue
                    edges = len(graph[neighbor])
                    # on grid edge
                    if j < n - 1 and edges == 3:
                        untangled[i][j] = neighbor
                        current_node = neighbor
                        visited.add(current_node)
                        break
                    # grid corner
                    elif j == n - 1 and edges == 2:
                        untangled[i][j] = neighbor
                        current_node = neighbor
                        visited.add(current_node)
                        break

            # All other rows should be the remaining nieghbor
            # of row i - 1 that isn't already visited
            else:
                above = untangled[i - 1][j]
                for neighbor in graph[above]:
                    if neighbor not in visited:
                        visited.add(neighbor)
                        untangled[i][j] = neighbor
                        break


p1, p2, p3 = None, None, None

for row in range(n):
    for col in range(n):
        if untangled[row][col] == '1':
            untangled[row][col] = "(47,30)"
        elif untangled[row][col] == '2':
            untangled[row][col] = "(29,59)"
        elif untangled[row][col] == '3':
            untangled[row][col] = "(56,35)"

with open("day6-out.txt", "w") as fp:
    for row in untangled:
        fp.write("---".join(row) + "\n")