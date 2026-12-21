import copy
from collections.abc import Callable

from global_utils.logger import logger
from global_utils.utils import read_file


def parse_data(string):
    return string.split(" ")


def get_operation(button: str) -> Callable[[int], int]:
    token = button[1 : len(button) - 1]
    a = None
    b = None
    OPERATIONS = {
        "append": lambda x: a if x == 0 else int(str(x) + str(a)),
        "divide": lambda x: x // a,
        "multiply": lambda x: x * a,
        "replace": lambda x: int("".join([b if ch == a else ch for ch in str(x)])),
        "oct": lambda x: int(oct(x)[2:]),
        "bksp": lambda x: 0 if len(str(x)) == 1 else int(str(x)[:-1]),
    }
    operation = None
    if token == "oct" or token == "bksp":
        return OPERATIONS[token]
    elif "*" in token:
        a = int(token[1:])
        operation = "multiply"
    elif "/" in token:
        a = int(token[1:])
        operation = "divide"
    elif "->" in token:
        a, b = token.split("->")
        operation = "replace"
    else:
        a = int(token)
        operation = "append"
    return OPERATIONS[operation]


def press_button(button, value):
    return get_operation(button)(value)


def solve(buttons):
    pile = [0]
    visited = {0}
    while pile:
        prev_screen_value = pile.pop()
        for button in buttons:
            next_screen_value = press_button(button, prev_screen_value)
            if len(str(next_screen_value)) > 4:
                next_screen_value = prev_screen_value
            if next_screen_value not in visited:
                pile.append(next_screen_value)
                visited.add(next_screen_value)
    return sum(visited)


def do_part_2() -> int:
    logger.info("Part 2")
    lines = read_file("data/input.txt")
    buttons = parse_data(lines[0])
    value = solve(buttons)
    logger.info(f"Total reachable number: {value}")
    return value
