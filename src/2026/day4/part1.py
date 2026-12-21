import math
from collections import Counter, deque

from global_utils.logger import logger
from global_utils.utils import read_file

ANY_COLOR = "?"


def compare(candidate, original):
    for i in range(len(candidate)):
        if ANY_COLOR in original[i]:
            continue
        if candidate[i] != original[i]:
            return False
    return True


def bfs_tree(pattern: str):
    freqs = Counter(pattern)
    available_characters = list(freqs)
    q = deque([""])
    while q:
        path = q.popleft()
        next = len(path)
        review = available_characters if pattern[next] == ANY_COLOR else [pattern[next]]
        for ch in review:
            next_path = path + ch
            size = math.ceil(len(pattern) / len(next_path))
            candidate = (next_path * size)[: len(pattern)]
            if compare(candidate, pattern):
                return len(next_path)
            q.append(next_path)

    return len(pattern)


def do_part_1() -> int:
    logger.info("Part 1")
    lines = read_file("data/input.txt")
    total_instructions = sum(bfs_tree(line) for line in lines)
    logger.info(f"Total instructions: {total_instructions}")
    return total_instructions
