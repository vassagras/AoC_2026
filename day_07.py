import os
import re

file = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), r"inputs\day_07"), 'r')
instructions = file.read().split("\n")
relative_instructions: [tuple] = []
midpoints: [tuple] = []

locations: dict[str, tuple] = {}
# Loop through all instructions and get the coordinates of the points which are known / can be calculated
for instruction in instructions:
    if inst := re.fullmatch(r"(\w+) is at ([+-]?\d+),([+-]?\d+)", instruction):
        locations[inst.group(1)] = (int(inst.group(2)), int(inst.group(3)))
    elif inst := re.fullmatch(r"(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)", instruction):
        p1, dx, dy, p2 = inst.group(1), int(inst.group(2)), int(inst.group(3)), inst.group(4)
        if p2 in locations:
            locations[p1] = (locations[p2][0] + dx, locations[p2][1] + dy)
        else:
            relative_instructions.append((p1, dx, dy, p2))
    elif inst := re.fullmatch(r"(\w+) is between (\w+) and (\w+)", instruction):
        p1, p2, p3 = inst.group(1), inst.group(2), inst.group(3)
        if {p2, p3}.issubset(locations):
            c2 = locations[p2]
            c3 = locations[p3]
            locations[p1] = ((c2[0] + c3[0]) // 2, (c2[1] + c3[1]) // 2)
        else:
            midpoints.append((p1, p2, p3))

has_changed = True
while has_changed:
    has_changed = False
    # Try pending relative rules
    for p1, dx, dy, p2 in relative_instructions[:]:
        if p1 not in locations and p2 in locations:
            locations[p1] = (locations[p2][0] + dx, locations[p2][1] + dy)
            relative_instructions.remove((p1, dx, dy, p2))
            has_changed = True
        elif p1 in locations and p2 not in locations:
            locations[p2] = (locations[p1][0] - dx, locations[p1][1] - dy)
            relative_instructions.remove((p1, dx, dy, p2))
            has_changed = True

    # Try pending midpoint rules
    for p1, p2, p3 in midpoints[:]:
        if p1 not in locations and p2 in locations and p3 in locations:
            c2, c3 = locations[p2], locations[p3]
            locations[p1] = ((c2[0] + c3[0]) // 2, (c2[1] + c3[1]) // 2)
            midpoints.remove((p1, p2, p3))
            has_changed = True
        elif p1 in locations and p2 in locations and p3 not in locations:
            c1, c2 = locations[p1], locations[p2]
            locations[p3] = (2 * c1[0] - c2[0], 2 * c1[1] - c2[1])
            midpoints.remove((p1, p2, p3))
            has_changed = True
        elif p1 in locations and p3 in locations and p2 not in locations:
            c1, c3 = locations[p1], locations[p3]
            locations[p2] = (2 * c1[0] - c3[0], 2 * c1[1] - c3[1])
            midpoints.remove((p1, p2, p3))
            has_changed = True

print("The coordinates of the SHOVEL point are: {},{}".format(int(locations["SHOVEL"][0]), int(locations["SHOVEL"][1])))
print()

#print("The coordinates of the giant X point are: {},{}".format(int(locations["X"][0]), int(locations["X"][1])))
# print()