import os
import re

file = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), r"inputs\day_06"), 'r')
instructions = [l.strip() for l in file.readlines()]

grid: dict[int, set[int]] = {}
for instruction in instructions:
    if inst := re.fullmatch(r"(\d+)-(\d+)", instruction):
        source_node, neighbor = int(inst.group(1)), int(inst.group(2))
        if source_node in grid:
            grid[source_node].add(neighbor)
        else:
            grid[source_node] = {neighbor}
        if neighbor in grid:
            grid[neighbor].add(source_node)
        else:
            grid[neighbor] = {source_node}

    elif inst := re.fullmatch(r"(\d+)-(\d+(?:,\d+)*)", instruction):
        source_node, neighbors = int(inst.group(1)), [int(i) for i in inst.group(2).split(",")]
        for n in neighbors:
            if source_node in grid:
                grid[source_node].add(n)
            else:
                grid[source_node] = {n}

            if n in grid:
                grid[n].add(source_node)
            else:
                grid[n] = {source_node}

while len(grid) > 1:

    perimeter = [node for node, neighbors in grid.items() if len(neighbors) < 4]
    for node in perimeter:
        for neighbor in grid[node]:
            if neighbor in grid:
                grid[neighbor].discard(node)
        del grid[node]

center_nodes = sorted(grid.keys())
print("Center Node ID: ", center_nodes)