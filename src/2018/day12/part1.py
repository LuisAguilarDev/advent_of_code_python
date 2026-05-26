from collections import defaultdict

from global_utils.utils import read_file
from global_utils.logger import logger


def get_input(lines: list[str]) -> tuple[list[str], dict[str, str]]:
    initial_state = list(lines[0].split(": ")[1])
    rules = defaultdict(lambda: ".")
    for line in lines[2:]:
        pattern, result = line.split(" => ")
        if result == "#":
            rules[pattern] = result
    return initial_state, rules


def get_next_generation(state: str, rules: dict[str, str], start_index: int = 0) -> tuple[str, int]:
    current = list()
    for i in range(-2, len(state) + 2):
      pattern = ""
      for j in range(-2,3):
        if i + j < 0 or i + j > len(state) - 1:
            pattern += "."
        else:
            pattern += state[i+j]
      current.append(rules[pattern])
      if i < 0:
          start_index -= 1
    return current, start_index


def sum_index(start: int, state: str) -> int:
    total = 0
    for i, ch in enumerate(state, start):
        if ch == "#":
            total += i
    return total
def get_next_generations(initial_state,rules,iterations = 20):
    current = initial_state
    index = 0
    for _ in range(0, iterations):
        current, index = get_next_generation(current, rules, index)
    return current, index

def do_part_1() -> bool:
    logger.info("Part 1")
    lines: list[str] = read_file("data/input.txt")
    initial_state, rules = get_input(lines)
    pots, index = get_next_generations(initial_state, rules, 20)
    total = sum_index(index, pots)
    logger.info(f"Total: {total}")
    return 2995 == total
