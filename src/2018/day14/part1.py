from global_utils.logger import logger


def get_score(n):
    s = [3, 7]
    p1, p2 = 0, 1
    while len(s) < n + 10:
        total = s[p1] + s[p2]
        if total >= 10:
            s.append(1)
            s.append(total - 10)
        else:
            s.append(total)
        p1 = (p1 + 1 + s[p1]) % len(s)
        p2 = (p2 + 1 + s[p2]) % len(s)
    return ''.join(map(str, s[n:n+10]))

def do_part_1() -> bool:
    logger.info("Part 1")
    result = get_score(84601)
    logger.info(f"Result: {result}")
    return "2688510125" == result
