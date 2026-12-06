from collections import Counter
from math import prod

from global_utils.logger import logger
from global_utils.utils import read_file


def do_part_2() -> int:
    logger.info("Part 2")
    list_ids = read_file("data/input.txt")
    c = Counter(list_ids)
    BOTTOM_N = 3
    multiply = prod(int(value) for value, _ in c.most_common()[-BOTTOM_N:])
    logger.info(f"Multiply total: {multiply}")
    return multiply
