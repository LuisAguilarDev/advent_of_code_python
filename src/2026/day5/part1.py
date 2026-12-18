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
    totals = set()
    for a in buttons:
        for b in buttons:
            for c in buttons:
                current = press_button(a, 0)
                totals.add(current)
                current = press_button(b, current)
                totals.add(current)
                current = press_button(c, current)
                totals.add(current)
    return sum(totals)


def do_part_1() -> int:
    logger.info("Part 1")
    lines = read_file("data/input.txt")
    buttons = parse_data(lines[0])
    value = solve(buttons)
    logger.info(f"Total reachable number: {value}")
    return value
