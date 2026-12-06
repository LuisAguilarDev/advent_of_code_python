from collections import Counter
from math import prod

from global_utils.logger import logger
from global_utils.utils import read_file


def do_part_1() -> int:
    logger.info("Part 1")
    list_ids = read_file("data/input.txt")
    c = Counter(list_ids)
    TOP_N = 3
    # multiply = 1
    # for id, n in c.most_common(TOP_N):
    #     multiply *= int(id)
    # can be written as
    multiply = prod(int(value) for value, _ in c.most_common(TOP_N))
    logger.info(f"Multiply total: {multiply}")
    return multiply
