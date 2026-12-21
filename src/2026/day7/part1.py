from global_utils.logger import logger
from global_utils.utils import read_file

TARGET = "SHOVEL"


def to_point(text: str) -> tuple[int, int]:
    x, y = map(int, text.split(","))
    return x, y


def parse_data(lines: list[str]) -> dict[str, set[str]]:
    locations_instructions = {}  # NODE position=(x,y),var=(dx,dy),A,B
    for line in lines:
        parts = line.split(" ")
        node = parts[0]
        match len(parts):
            case 4:  # NODE  is  at       x,y [3]
                locations_instructions[node] = (
                    "at",
                    to_point(parts[3]),
                )
            case 5:  # NODE  is          dx,dy [2]   from NODE [4]
                locations_instructions[node] = (
                    "from",
                    to_point(parts[2]),
                    parts[4],
                )
            case 6:  # NODE is between     NODE [3]   and NODE [5]
                locations_instructions[node] = (
                    "between",
                    parts[3],
                    parts[5],
                )
    return locations_instructions


def get_positions(locations_instructions):
    positions = {}
    undiscovered = set(locations_instructions)
    while TARGET not in positions:
        for position in undiscovered:
            # already discovered
            if position in positions:
                continue
            # NODE position=(x,y),var=(dx,dy),A,B
            #            0            1       2 3
            data = locations_instructions[position]
            if data[0] == "at":
                positions[position] = data[1]
            elif data[0] == "from" and data[2] in positions:
                positions[position] = (
                    positions[data[2]][0] + data[1][0],
                    positions[data[2]][1] + data[1][1],
                )
            elif data[0] == "between" and data[1] in positions and data[2] in positions:
                x1, y1 = positions[data[1]]
                x2, y2 = positions[data[2]]
                positions[position] = (x1 + ((x2 - x1) // 2), y1 + ((y2 - y1) // 2))
    return positions


def do_part_1() -> int:
    logger.info("Part 1")
    lines = read_file("data/input.txt")
    locations_instructions = parse_data(lines)
    positions = get_positions(locations_instructions)
    logger.info(f"{positions[TARGET]=}")
    return positions[TARGET]
