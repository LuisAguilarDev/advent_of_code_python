from global_utils.logger import logger
from global_utils.utils import read_file

PATTERN = "roygbv"
POSITIONS = {color: index for index, color in enumerate(PATTERN)}
START = "r"


def get_distance(current_waypoint, next_waypoint):
    d = POSITIONS[next_waypoint] - POSITIONS[current_waypoint]
    # if d == 0:
    #     return len(PATTERN)
    # else:
    #     return d % len(PATTERN)
    # can be written as
    return 6 if d == 0 else d % len(PATTERN)


def run_program(instructions: str) -> int:
    # distance = 0
    # start = "r"
    # for end in instructions:
    #     distance += get_distance(current_waypoint, next_waypoint)
    #     start = end
    # return distance
    # can be written as
    return sum(
        get_distance(start, end)
        for start, end in zip(list(START + instructions), list(instructions))
    )


def do_part_1() -> int:
    logger.info("Part 1")
    instructions = read_file("data/input.txt")
    distance = run_program(instructions[0])
    logger.info(f"Distance total: {distance}")
    return distance
