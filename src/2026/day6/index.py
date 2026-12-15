from global_utils.logger import logger

from .part1 import do_part_1
from .part2 import do_part_2


def main():
    logger.info("---- Day 6: Obscured Airfield ----")
    result_part_1 = do_part_1()
    assert result_part_1 == "1591"
    result_part_2 = do_part_2()
    assert result_part_2 == (43, 53)


if __name__ == "__main__":
    main()
