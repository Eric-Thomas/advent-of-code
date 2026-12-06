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

    non_middle_nodes = set()
    while len(non_middle_nodes) + 1 < len(graph):
        nodes_on_edge = set()
        for node, neighbors in graph.items():
            if sum(1 for node in neighbors if node not in non_middle_nodes) < 4:
                nodes_on_edge.add(node)

        non_middle_nodes = non_middle_nodes.union(nodes_on_edge)
    print(set(graph.keys()) - non_middle_nodes)