from global_utils.utils import read_file
from global_utils.logger import logger
from .part1 import parse_input, run_combat


def find_min_elf_power(lines: list[str]) -> tuple[int, int, int]:
    """Find the lowest elf attack power that lets every elf survive.
    Returns (attack_power, outcome, full_rounds)."""
    ap = 4
    while True:
        grid, units = parse_input(lines, elf_ap=ap)
        outcome, rounds = run_combat(grid, units, abort_on_elf_death=True)
        if outcome is not None:
            return ap, outcome, rounds
        ap += 1


def do_part_2() -> bool:
    logger.info("Part 2")
    lines: list[str] = read_file("data/input.txt")
    ap, outcome, rounds = find_min_elf_power(lines)
    logger.info(f"Min elf AP: {ap}, combat ends after {rounds} full rounds, outcome: {outcome}")
    return outcome == 37992
