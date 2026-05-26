from global_utils.utils import read_file
from global_utils.logger import logger


# Positions and directions are complex numbers: z = x + y*j  (y grows downward).
# A cart is a list [position, direction, intersections_seen] so move_cart can
# mutate it in place.

DIRECTIONS = {"^": -1j, "v": 1j, "<": -1, ">": 1}

TRACK_UNDER_CART = {"^": "|", "v": "|", "<": "-", ">": "-"}

# Curves reflect the direction (they are not pure rotations):
#   "/"  : (dx, dy) -> (-dy, -dx)   right<->up,   left<->down
#   "\\" : (dx, dy) -> ( dy,  dx)   right<->down, left<->up
CURVE_TURN = {
    "/": lambda d: -1j * d.conjugate(),  # refleja y rota
    "\\": lambda d:  1j * d.conjugate(),
}


def parse_input(lines: list[str]) -> tuple[list[list[str]], list[list]]:
    """Return (grid, carts). Carts are removed from the grid and the cell
    underneath each cart is restored to its track piece."""
    grid: list[list[str]] = []
    carts: list[list] = []
    for y, line in enumerate(lines):
        row = list(line)
        for x, ch in enumerate(row):
            if ch in DIRECTIONS:
                carts.append([complex(x, y), DIRECTIONS[ch], 0])
                row[x] = TRACK_UNDER_CART[ch]
        grid.append(row)
    return grid, carts


# Intersection sequence: left, straight, right (then repeats).
# In y-down coords, multiplying by 1j is a clockwise (right) turn,
# and multiplying by -1j is a counter-clockwise (left) turn.
def move_cart(cart: list, grid: list[list[str]]) -> None:
    INTERSECTION_TURN = [-1j, 1, 1j]
    cart[0] += cart[1]
    track = grid[int(cart[0].imag)][int(cart[0].real)]
    if track in CURVE_TURN:
        cart[1] = CURVE_TURN[track](cart[1])
    elif track == "+":
        cart[1] *= INTERSECTION_TURN[cart[2] % 3]
        cart[2] += 1


def find_first_crash(grid: list[list[str]], carts: list[list]) -> tuple[int, int]:
    """Run ticks until two carts share a cell. Crash is detected immediately
    after each cart moves (mid-tick), so reading-order matters."""
    while True:
        carts.sort(key=lambda c: (c[0].imag, c[0].real))
        for i, cart in enumerate(carts):
            move_cart(cart, grid)
            for j, other in enumerate(carts):
                if i != j and other[0] == cart[0]:
                    return int(cart[0].real), int(cart[0].imag)


def do_part_1() -> bool:
    logger.info("Part 1")
    lines: list[str] = read_file("data/input.txt")
    grid, carts = parse_input(lines)
    x, y = find_first_crash(grid, carts)
    result = f"{x},{y}"
    logger.info(f"First crash at: {result}")
    return "100,21" == result
