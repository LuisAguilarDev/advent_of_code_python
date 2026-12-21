from global_utils.logger import logger
from global_utils.utils import read_file

TARGET = "SHOVEL"


def to_point(text: str) -> tuple[int, int]:
    x, y = map(int, text.split(","))
    return x, y


def parse_data(lines: list[str]) -> dict[str, list[tuple]]:
    # a node can have several rules, so each node keeps a list of them
    locations_instructions = {}
    for line in lines:
        parts = line.split(" ")
        node = parts[0]
        match len(parts):
            case 4:  # NODE  is  at       x,y [3]
                instruction = ("at", to_point(parts[3]))
            case 5:  # NODE  is          dx,dy [2]   from NODE [4]
                instruction = ("from", to_point(parts[2]), parts[4])
            case 6:  # NODE is between     NODE [3]   and NODE [5]
                instruction = ("between", parts[3], parts[5])
            case _:
                continue
        locations_instructions.setdefault(node, []).append(instruction)
    return locations_instructions


def resolve(instruction, positions):
    # returns the position given by one rule, or None if its references are unknown
    kind = instruction[0]
    if kind == "at":
        return instruction[1]
    if kind == "from" and instruction[2] in positions:
        x, y = positions[instruction[2]]
        dx, dy = instruction[1]
        return x + dx, y + dy
    if (
        kind == "between"
        and instruction[1] in positions
        and instruction[2] in positions
    ):
        x1, y1 = positions[instruction[1]]
        x2, y2 = positions[instruction[2]]
        return x1 + ((x2 - x1) // 2), y1 + ((y2 - y1) // 2)
    return None


def get_positions(locations_instructions):
    positions = {}
    undiscovered = set(locations_instructions)
    while True:
        found = False
        for position in undiscovered:
            # already discovered
            if position in positions:
                continue
            # the first rule that can be resolved gives the position
            for instruction in locations_instructions[position]:
                result = resolve(instruction, positions)
                if result is not None:
                    found = True
                    positions[position] = result
                    break
        if not found:
            break
    return positions


def dependencies(instruction) -> tuple[str, ...]:
    kind = instruction[0]
    if kind == "from":
        return (instruction[2],)
    if kind == "between":
        return (instruction[1], instruction[2])
    return ()


def trace(target, positions, locations_instructions):
    pile = [target]
    visited = {target}
    path = [target]
    while pile:
        reference = pile.pop(0)
        for node, instructions in locations_instructions.items():
            for instruction in instructions:
                next = dependencies(instruction)
                if reference == node or reference in next:
                    A = [node]
                    A.extend(list(next))
                    for next_node in A:
                        # print(next_node, next_node in positions)
                        if next_node not in visited and next_node not in positions:
                            path.append(next_node)
                            visited.add(next_node)
                            pile.append(next_node)
    print("HH" in visited, "was visited???")
    return path


# nodes = [
#     "X",           HF is between WQGKGN and X
#     "HF",          HFFK is between HF and JK
#     "WQGKGN",      GH is between HVQDR and WQGKGN
#                    WQGKGN is between BNBVKK and N
#     "HFFK",        HFFK is between GDDBH and JK
#                    HFFK is between HF and JK
#     "JK",
#     "GH",          BWH is between HVQDR and WCN
#     "HVQDR",       HVQDR is at 12491,17215
#     "BNBVKK",      FVQPG is between BNBVKK and N
#     "N",
#     "BWH",         BWH is between WTFNDV and MDQKS
#     "WCN",         WCN is at 12267,17859
#     "FVQPG",       FVQPG is between BSTMNC and FW
# ]


def locate_path(path, positions, locations_instructions):
    iter = 0
    while path:
        node = path.pop()
        if locations_instructions.get(node):
            current = []
            for data in locations_instructions.get(node):
                print(data)
                current.append(data)
                location_text = data[0]
                if location_text == "from":
                    print(positions.get(data[2]))
                if location_text == "between":
                    print(positions.get(data[1]), data[1], "A")
                    print(positions.get(data[2]), data[2], "B")
        if iter == 1:
            break
        iter += 1
    return positions


def do_part_2() -> int:
    logger.info("Part 2")
    lines = read_file("data/input.txt")
    locations_instructions = parse_data(lines)
    positions = get_positions(locations_instructions)
    path = trace("X", positions, locations_instructions)
    positions = locate_path(path, positions, locations_instructions)
    logger.info(f"{positions=},{len(locations_instructions)=},{path=}")
    # return positions[TARGET]
