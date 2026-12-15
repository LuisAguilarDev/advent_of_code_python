from collections import Counter
from math import prod

from global_utils.logger import logger
from global_utils.utils import read_file


def parse() -> list[int]:
    return map(int, read_file("data/input.txt"))


def do_part_2() -> int:
    logger.info("Part 2")
    numbers = parse()
    freqs = Counter(
        numbers
    )  # que guarda realmente debe ser el nombre c -> frequencies # seqs
    BOTTOM_N = 3
    result = prod(
        k for k, _ in freqs.most_common()[-BOTTOM_N:]
    )  # usar el estandar para la notacion
    logger.info(f"{result=}")
    return result
