from global_utils.logger import logger

from .part1 import do_part_1
from .part2 import do_part_2


def main():
    logger.info("---- Day 2: Fulminating Farmland ----")
    result_part_1 = do_part_1()
    assert result_part_1 == 3773
    result_part_2 = do_part_2()
    assert result_part_2 == 6151


if __name__ == "__main__":
    main()
