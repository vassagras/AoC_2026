import os
import re

def append_button(value: int, digit: int) -> int:
    if value == 0:
        return digit
    return int(str(value) + str(digit))

def replace_button(value: int, from_digit: int, to_digit: int) -> int:
    replaced = str(value).replace(str(from_digit), str(to_digit))
    return int(replaced) if replaced else 0

def multiply_button(value: int, digit: int) -> int:
    return value * digit

def divide_button(value: int, digit: int) -> int:
    return value // digit

def oct_button(value: int) -> int:
    return int(oct(value)[2:])

def backspace_button(value: int) -> int:
    return value // 10

buttons = {"->": replace_button, "*": multiply_button, "/": divide_button, "oct": oct_button, "bksp": backspace_button,}

file = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), r"inputs\day_05"), 'r')
fancy_microwave = file.read().strip().replace("[", "").replace("]", "").split()
print(fancy_microwave)

part1_sum = 0
numbers_set = set()
MAX_DEPTH = 3

for _op in fancy_microwave:
    op = re.sub(r"\d+", "", _op)
    print(op)


