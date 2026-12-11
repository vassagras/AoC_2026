import os
from collections import Counter

WAYPOINTS = {c: i for i, c in enumerate("roygbv")}
WAYPOINTS_LEN = len(WAYPOINTS)

def count_steps(instructions, order=None, start_index=0):
    if order is not None:
        counts = Counter(instructions)
        instructions = "".join(c * counts[c] for c in order if c in counts)

    current_index = start_index
    steps = 0

    for c in instructions:
        next_index = WAYPOINTS[c]
        if next_index > current_index:
            steps += next_index - current_index
        elif next_index == current_index:
            steps += WAYPOINTS_LEN
        else:
            steps += next_index + (WAYPOINTS_LEN - current_index)
        current_index = next_index

    return steps

file = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), r"inputs\day_2"), 'r')

program = [ch for ch in file.read() if not ch.isspace()]

print("Part 1 result: {}".format(count_steps(program)))
print()

print("Part 2 result: {}".format(count_steps(program, "rvbgyo")))
print()
