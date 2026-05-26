from global_utils.logger import logger


def find_sequence(target: str) -> int:
    pattern = [int(c) for c in target]
    n = len(pattern)
    s = [3, 7]
    p1, p2 = 0, 1
    while True:
        total = s[p1] + s[p2]
        if total >= 10:
            s.append(1)
            if len(s) >= n and s[-n:] == pattern:
                return len(s) - n
            s.append(total - 10)
        else:
            s.append(total)
        if len(s) >= n and s[-n:] == pattern:
            return len(s) - n
        p1 = (p1 + 1 + s[p1]) % len(s)
        p2 = (p2 + 1 + s[p2]) % len(s)


def do_part_2() -> bool:
    logger.info("Part 2")
    result = find_sequence("084601")
    logger.info(f"Recipes before sequence: {result}")
    return 20188250 == result
