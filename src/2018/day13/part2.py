from global_utils.utils import read_file
from global_utils.logger import logger
from .part1 import parse_input, move_cart


def find_last_cart(grid: list[list[str]], carts: list[list]) -> tuple[int, int]:
    """Run ticks removing both carts on every collision. Stop when one remains."""
    while len(carts) > 1:
        carts.sort(key=lambda c: (c[0].imag, c[0].real))
        removed: set[int] = set()
        for i, cart in enumerate(carts):
            if i in removed:
                continue
            move_cart(cart, grid)
            for j, other in enumerate(carts):
                if i == j or j in removed:
                    continue
                if other[0] == cart[0]:
                    removed.add(i)
                    removed.add(j)
                    break
        carts = [c for i, c in enumerate(carts) if i not in removed]
    last = carts[0]
    return int(last[0].real), int(last[0].imag)


def do_part_2() -> bool:
    logger.info("Part 2")
    lines: list[str] = read_file("data/input.txt")
    grid, carts = parse_input(lines)
    x, y = find_last_cart(grid, carts)
    result = f"{x},{y}"
    logger.info(f"Last cart at: {result}")
    return "113,109" == result
