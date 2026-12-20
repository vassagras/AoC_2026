import os
import re
from collections import defaultdict


def append_button(value: int, digit: int) -> int:
    if value == 0:
        return digit
    return int(str(value) + str(digit))

def replace_button(value: int, from_digit: int, to_digit: int) -> int:
    replaced = str(value).replace(str(from_digit), str(to_digit))
    return int(replaced) if replaced else value

def multiply_button(value: int, digit: int) -> int:
    return value * digit

def divide_button(value: int, digit: int) -> int:
    return value // digit

def oct_button(value: int) -> int:
    return int(oct(value)[2:])

def backspace_button(value: int) -> int:
    return value // 10

def press_buttons(value, operators):
    _value = value
    new_values = set()
    for operator in operators:
        if m := re.fullmatch(r"\*(\d+)", operator):
            new_values.add(multiply_button(_value, int(m.group(1))))
        elif m := re.fullmatch(r"/(\d+)", operator):
            new_values.add(divide_button(_value, int(m.group(1))))
        elif m := re.fullmatch(r"(\d+)->(\d+)", operator):
            d1, d2 = m.groups()
            new_values.add(replace_button(_value, int(d1), int(d2)))
        elif operator == "oct":
            new_values.add(oct_button(_value))
        elif operator == "bksp":
            new_values.add(backspace_button(_value))
        elif m:= re.fullmatch(r"\d+", operator):
            new_values.add(append_button(_value, int(m.group(0))))

    return new_values

file = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), r"inputs\day_05"), 'r')
operators = file.read().strip().replace("[", "").replace("]", "").split()

MAX_DEPTH = 3
layers: dict[int, set[int]] = {i: ({0} if i == 0 else set()) for i in range(MAX_DEPTH + 1)}
visited: set[int] = {0}

for depth in range(MAX_DEPTH):
    next_depth = depth + 1
    for current_value in layers[depth]:
        for nxt in press_buttons(current_value, operators):
            if nxt not in visited:
                visited.add(nxt)
                layers[next_depth].add(nxt)

print("Part 1 result: {}".format(sum(visited)))
print()

layers: defaultdict[int, set[int]] = defaultdict(set)
layers[0] = {0}
visited: set[int] = {0}

depth = 0
while layers[depth]:
    next_depth = depth + 1
    for current_value in layers[depth]:
        for nxt in press_buttons(current_value, operators):
            if nxt >= 0 and len(str(nxt)) <= 4 and nxt not in visited:
                visited.add(nxt)
                layers[next_depth].add(nxt)
    depth = next_depth

print("Part 2 result: {}".format(sum(visited)))
print()