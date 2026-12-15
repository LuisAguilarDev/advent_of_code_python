from global_utils.logger import logger
from global_utils.utils import read_file

TREE = "#"
GROUND = "."


def parse_data(contents) -> list[list[str]]:
    map = []
    coordinates = set()
    for line in contents:
        map.append(list(line))
    for r, row in enumerate(map):
        for c, value in enumerate(row):
            if value == TREE:
                coordinates.add((r, c))
    return coordinates


def rotate_vector(vector: tuple[int, int]):
    r, c = vector
    return (c, -r)


def get_opposite_vector(vector: tuple[int, int]) -> tuple[int, int]:
    r, c = vector
    return (-r, -c)


def add_vector(pos: tuple[int, int], vector: tuple[int, int]) -> tuple[int, int]:
    return (pos[0] + vector[0], pos[1] + vector[1])


def get_vector(pos1: tuple[int, int], pos2: tuple[int, int]) -> tuple[int, int]:
    return (pos2[0] - pos1[0], pos2[1] - pos1[1])


def count_squares(coordinates: set):
    coords = list(coordinates)
    found_squares = set()
    visited = set()
    for i in range(len(coords)):
        for j in range(len(coords)):
            if i == j or (i, j) in visited or (j, i) in visited:
                continue
            visited.add((i, j))
            A = coords[i]
            B = coords[j]

            ab = get_vector(A, B)
            rotated_vector = rotate_vector(ab)
            opposite_vector = get_opposite_vector(rotated_vector)
            for vector in (rotated_vector, opposite_vector):
                C = add_vector(B, vector)
                D = add_vector(A, vector)

                if C in coordinates and D in coordinates:
                    square = tuple(sorted((A, B, C, D)))
                    found_squares.add(square)
    return len(found_squares)


def do_part_2() -> int:
    logger.info("Part 2")
    lines = read_file("data/input.txt")
    coordinates = parse_data(lines)
    total = count_squares(coordinates)
    logger.info(f"Total squares: {total}")
    return total
