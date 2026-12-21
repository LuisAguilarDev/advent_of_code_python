import math

from global_utils.logger import logger
from global_utils.utils import read_file

TARGET = "SHOVEL"


def to_point(text: str) -> tuple[int, int]:
    x, y = map(int, text.split(","))
    return x, y


def parse_data(lines: list[str]) -> dict[str, set[str]]:
    data = []
    for line in lines:
        parts = line.split(" ")
        info = parts[-1:]
        data.append(info[0])
    return data[0], int(data[1]), int(data[2])


def get_extended_seed(seed, password_start, password_length):
    # como detecto el ciclo el string crece exponencialmente 1 2 3 4 5 6
    password = seed
    step = 0
    while len(password) < (password_start + password_length):
        password = password + password[step : (step * 2) + 1][::-1]
        step += 1
    return password


def get_password(extended_seed, password_start, password_length):
    return extended_seed[password_start - 1 : password_start + password_length - 1]


def quadratic_formula_positive(a, b, c):
    discriminante = b**2 - 4 * a * c
    return (-b + math.sqrt(discriminante)) / (2 * a)


def do_part_2() -> int:
    logger.info("Part 2")
    lines = read_file("data/input.txt")
    seed, password_start, password_length = parse_data(lines)
    password_start += password_start + 100_000_000_000_000
    steps = math.ceil(quadratic_formula_positive(1, 1, -2 * 100_000_000_000_000))
    print(steps * 0.001 / 3600, "hours")
    # password_length = 16
    # extended_seed = get_extended_seed(seed, password_start, password_length)
    # password = get_password(extended_seed, password_start, password_length)
    # logger.info(f"{password=}")
    # return password
