from collections import defaultdict, deque

from global_utils.logger import logger
from global_utils.utils import read_file
from src.constants.constants import plus_directions

FIXED_POSITIONS: dict[str, tuple[int, int]] = {
    "1": (47, 30),
    "2": (29, 59),
    "3": (56, 35),
}
TARGET_NODE = "2026"
# got in part 1
CENTER_NODE = "1591"


def parse_data(contents: list[str]) -> dict[str, set[str]]:
    graph: dict[str, set[str]] = defaultdict(set)
    for line in contents:
        line = line.strip()
        if not line:
            continue
        node, connections = line.split("-")
        for neighbor in connections.split(","):
            graph[node].add(neighbor)
            graph[neighbor].add(node)
    return graph


def update_min_max(references, dot):
    min_h, max_h, min_w, max_w = references
    x, y = dot
    return [min(min_h, y), max(max_h, y), min(min_w, x), max(max_w, x)]


def get_shortest_path(graph, start, end):
    if start == end:
        return 0
    queue = deque([[start]])
    visited = {start, CENTER_NODE}
    while queue:
        path = queue.popleft()
        current = path[-1]
        for neighbor in graph.get(current, []):
            if neighbor == end:
                return len(path + [neighbor])
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(path + [neighbor])


def place_node(node, coord, coords, positions):
    coords[coord] = node
    positions[node] = coord


def place_first_nodes(center, graph, coords, positions):
    left, top, bottom, right = (-1, 0), (0, 1), (0, -1), (1, 0)
    neighbors = list(graph[center])
    # place first node to the left
    left_node = neighbors.pop()
    place_node(left_node, left, coords, positions)

    # at two positions steps should be the next nodes and will be placed top and bottom
    top_node, bottom_node = [
        neighbor
        for neighbor in neighbors
        if get_shortest_path(graph, left_node, neighbor) == 3
    ]
    place_node(top_node, top, coords, positions)
    place_node(bottom_node, bottom, coords, positions)

    # place last node to the right
    rigth_node = next(n for n in neighbors if n not in {bottom_node, top_node})
    place_node(rigth_node, right, coords, positions)


def get_grid(graph):
    coords = {(0, 0): CENTER_NODE}
    positions = {CENTER_NODE: (0, 0)}
    # random places but saving proper relations
    place_first_nodes(CENTER_NODE, graph, coords, positions)
    references = [-1, 1, -1, 1]  # min_h, max_h, min_w, max_w
    queue = deque(graph[CENTER_NODE])
    while queue:
        node = queue.popleft()
        x, y = positions[node]
        # this will be placed at the end on the available side
        pending = []
        for neighbor in graph[node]:
            if neighbor not in positions:
                connections = graph[neighbor]
                already_placed = set(positions).intersection(connections)
                if len(already_placed) >= 2:
                    x1, y1 = positions[already_placed.pop()]
                    x2, y2 = positions[already_placed.pop()]
                    dot = max(x1, x2, key=abs), max(y1, y2, key=abs)
                    # update state
                    references = update_min_max(references, dot)
                    place_node(neighbor, dot, coords, positions)
                    queue.append(neighbor)
                else:
                    pending.append(neighbor)
        for neighbor in pending:
            if neighbor in positions:
                continue
            x, y = positions[node]
            available_positions = [
                (dx, dy)
                for dx, dy in plus_directions
                if not coords.get((x + dx, y + dy), None)
            ]
            if len(available_positions) == 1:
                dx, dy = available_positions.pop()
                dot = (x + dx, y + dy)
                references = update_min_max(references, dot)
                place_node(neighbor, dot, coords, positions)
                queue.append(neighbor)

    return build_grid(coords, *references)


def build_grid(coords, y_min, y_max, x_min, x_max):
    grid = []
    for y in range(y_min, y_max + 1):
        row = []
        for x in range(x_min, x_max + 1):
            row.append(coords.get((x, y)))
        grid.append(row)
    return grid


def get_grid_positions(grid: list[list[str | None]]) -> dict[str, tuple[int, int]]:
    pos: dict[str, tuple[int, int]] = {}
    for y, row in enumerate(grid):
        for x, node_id in enumerate(row):
            if node_id is not None:
                pos[node_id] = (x, y)
    return pos


def rotate_until_valid_grid(grid):
    positions = get_grid_positions(grid)
    # x e y pueden estar invertidas
    x1, y1 = positions["1"]
    x2, y2 = positions["2"]
    x3, y3 = positions["3"]

    if not (x3 > x1 > x2 or x2 > x1 > x3 or y2 > y3 > y1 or y1 > y3 > y2):
        # si ninguna relacion es valida estan invertidas y -> x, x -> y
        grid = [list(fila) for fila in zip(*grid)]
        positions = get_grid_positions(grid)

    x1, y1 = positions["1"]
    x2, y2 = positions["2"]
    x3, y3 = positions["3"]
    if not (x3 > x1 > x2):
        # rotate horizontaly
        grid = [list(reversed(line)) for line in grid]

    if not (y1 < y3 < y2):
        # rotate vertically
        grid = list(reversed(grid))
    return grid


def get_offset(grid):
    for y, line in enumerate(grid):
        for x, node_id in enumerate(line):
            if node_id in FIXED_POSITIONS:
                xr, yr = FIXED_POSITIONS[node_id]
                return xr - x, yr - y


def do_part_2() -> tuple[int, int] | None:
    logger.info("Part 2")
    lines = read_file("data/input.txt")
    graph = parse_data(lines)
    grid = get_grid(graph)
    grid = rotate_until_valid_grid(grid)
    offset_x, offset_y = get_offset(grid)
    positions = get_grid_positions(grid)
    x, y = positions.get(TARGET_NODE)
    target_coords = (x + offset_x, y + offset_y)
    logger.info(f"Light {TARGET_NODE} coordinates: {target_coords}")
    return target_coords
