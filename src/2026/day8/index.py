from global_utils.logger import logger

from .part1 import do_part_1
from .part2 import do_part_2


def main():
    logger.info("---- Day 8: Word Pass ----")
    result_part_1 = do_part_1()
    # assert result_part_1 == "hfcwjvcpqhvwjpqh"
    result_part_2 = do_part_2()
    # assert result_part_2 == (11310, 17924)


if __name__ == "__main__":
    main()
