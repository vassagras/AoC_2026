import os

file = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), r"inputs\day_03"), 'r')
grid = [r.strip() for r in file.readlines()]

count_of_squares = 0
for i, row in enumerate(grid):
    for left_edge in range(0, len(row)):
        if row[left_edge] == "#":
            for right_edge in range(left_edge+1, len(row)):
                if row[right_edge] == "#":
                    side = right_edge - left_edge
                    bottom_row = i + side
                    if (bottom_row < len(grid)
                        and grid[bottom_row][left_edge] == "#"
                        and grid[bottom_row][right_edge] == "#"):
                            count_of_squares += 1

print("Part 1 result: {}".format(count_of_squares))
print()