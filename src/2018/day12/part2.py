from global_utils.utils import read_file
from global_utils.logger import logger
from .part1 import get_input, get_next_generation, sum_index


def trim(state: list[str], offset: int) -> tuple[list[str], int]:
    """Drop empty pots from both ends so state[0] is the first live pot."""
    s = "".join(state)
    left = s.find("#")
    if left == -1:
        return [], offset
    right = s.rfind("#")
    return list(s[left:right + 1]), offset + left


def get_next_generations(initial_state, rules, iterations):
    state, offset = list(initial_state), 0
    seen: dict[str, tuple[int, int]] = {}
    for gen in range(iterations):
        state, offset = get_next_generation(state, rules, offset)
        state, offset = trim(state, offset)
        pattern = "".join(state)
        if pattern in seen:
            prev_gen, prev_offset = seen[pattern]
            cycle_len = gen - prev_gen
            offset_per_cycle = offset - prev_offset
            steps_remaining = iterations - gen - 1
            full_cycles, leftover = divmod(steps_remaining, cycle_len)
            offset += full_cycles * offset_per_cycle
            for _ in range(leftover):
                state, offset = get_next_generation(state, rules, offset)
            return state, offset
        seen[pattern] = (gen, offset)
    return state, offset


def do_part_2() -> bool:
    logger.info("Part 2")
    lines: list[str] = read_file("data/input.txt")
    initial_state, rules = get_input(lines)
    pots, offset = get_next_generations(initial_state, rules, 50_000_000_000)
    total = sum_index(offset, pots)
    logger.info(f"Total: {total}")
    return 3650000000377 == total
