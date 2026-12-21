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
    extended_seed = seed
    step = 0
    while len(extended_seed) < (password_start + password_length):
        extended_seed += extended_seed[step : (step * 2) + 1][::-1]
        step += 1
    return extended_seed


def get_password(extended_seed, password_start, password_length):
    return extended_seed[password_start - 1 : password_start + password_length - 1]


def do_part_1() -> int:
    logger.info("Part 1")
    lines = read_file("data/sample2.txt")
    seed, password_start, password_length = parse_data(lines)
    extended_seed = get_extended_seed(seed, password_start, password_length)
    print(extended_seed)
    password = get_password(extended_seed, password_start, password_length)
    logger.info(f"{password=}")
    return password
