from collections import Counter

from global_utils.logger import logger
from global_utils.utils import read_file

PATTERN = "roygbv"
START = "r"
POSITIONS = {color: index for index, color in enumerate(PATTERN)}


def get_distance(current_waypoint, next_waypoint):
    d = POSITIONS[next_waypoint] - POSITIONS[current_waypoint]
    return 6 if d == 0 else d % len(PATTERN)


def run_program(instructions: str) -> int:
    return sum(
        get_distance(start, end)
        for start, end in zip(list(START + instructions), list(instructions))
    )


def sort_instructions(instructions):
    freqs = Counter(list(instructions))
    ranked = sorted(PATTERN, key=lambda color: get_distance(START, color), reverse=True)
    # new_instructions = ""
    # for color in ranked:
    #     new_instructions += color * freqs[w]
    # return new_instructions
    # can be written as we cant use sum cause it is a string
    return "".join(color * freqs[color] for color in ranked)


def do_part_2() -> int:
    logger.info("Part 2")
    instructions = read_file("data/input.txt")
    distance = run_program(sort_instructions(instructions[0]))
    logger.info(f"Distance total: {distance}")
    return distance
