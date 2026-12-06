from global_utils.logger import logger
from global_utils.utils import read_file

TREE = "#"
GROUND = "."


def parse_data(contents) -> list[list[str]]:
    banks = []
    for line in contents:
        banks.append(list(line))
    return banks


SQUARE_PATTERN = "####"


def get_squares_from_position(r, c, grid) -> int:
    R, C = len(grid), len(grid[0])
    dr, dc = R - r - 1, C - c - 1
    max_square_size = min(dr, dc)
    count = 0
    for size in range(1, max_square_size + 1):
        coordinates = [(r, c), (r + size, c), (r, c + size), (r + size, c + size)]
        pattern = "".join(grid[cr][cc] for (cr, cc) in coordinates)
        if pattern == SQUARE_PATTERN:
            count += 1
    return count


# this is too slow
def get_rotated_squares(r, c, grid):
    R, C = len(grid), len(grid[0])

    def in_bounds(r: int, c: int) -> bool:
        return 0 <= r < R and 0 <= c < C

    dr, dc = R - r - 1, C - c - 1
    count = 0
    if dr == 0 or dc == 0:
        return count
    max_square_size = dc + R - dc - 1
    for size in range(2, max_square_size + 1):
        for i in range(1, size):
            da, db = i, size - i
            coordinates = [
                (r, c),
                (r + da, c + db),
                (r + da + db, c + db - da),
                (r + db, c - da),
            ]
            if any(not in_bounds(cr, cc) for cr, cc in coordinates):
                continue
            pattern = "".join(grid[cr][cc] for (cr, cc) in coordinates)
            if pattern == SQUARE_PATTERN:
                count += 1
    return count


def count_squares(grid):
    count = 0
    for r, r_content in enumerate(grid):
        for c, tile in enumerate(r_content):
            if tile == GROUND:
                continue
            count += get_squares_from_position(r, c, grid)
            count += get_rotated_squares(r, c, grid)
    return count


def do_part_2() -> int:
    logger.info("Part 2")
    lines = read_file("data/input.txt")
    grid = parse_data(lines)
    total = count_squares(grid)
    logger.info(f"Total squares: {total}")
    return total
