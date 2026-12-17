from global_utils.logger import logger
from global_utils.utils import read_file

ANY_COLOR = "?"


def compare(candidate, original):
    for i in range(len(candidate)):
        if ANY_COLOR in original[i]:
            continue
        if candidate[i] != original[i]:
            return False
    return True


def is_valid(candidate, original) -> bool:
    step = len(candidate)
    pieces = [original[i : i + step] for i in range(0, len(original), step)]
    if pieces and len(pieces[-1]) < step:
        pieces[-1] += "?" * (step - len(pieces[-1]))
    for ch_pos in zip(*pieces):
        posibilities = set(ch_pos)
        posibilities.discard(ANY_COLOR)
        if len(posibilities) > 1:
            return False
    return True


def solve(pattern):
    for i in range(len(pattern)):
        candidate = pattern[: i + 1]
        if is_valid(candidate, pattern):
            return len(candidate)


def do_part_2() -> int:
    logger.info("Part 2")
    lines = read_file("data/input.txt")
    total_instructions = solve("".join(lines))
    logger.info(f"Total instructions: {total_instructions}")
    return total_instructions
