from global_utils.utils import read_file
from global_utils.logger import logger

parse_input = lambda lines: [
    (
        [int(x) for x in lines[i][9:-1].split(", ")],
        [int(x) for x in lines[i + 1].split(" ")],
        [int(x) for x in lines[i + 2][9:-1].split(", ")],
    )
    for i in range(0, len(lines) - 2, 4)
    if lines[i].startswith("Before:")
]

def program(input_r, ins, A, B, C) -> list[int]:
    R = list(input_r) if input_r else [0, 0, 0, 0]

    operations = {
        0:  lambda A, B: R[A] + R[B],                # addr
        1:  lambda A, B: R[A] + B,                   # addi
        2:  lambda A, B: R[A] * R[B],                # mulr
        3:  lambda A, B: R[A] * B,                   # muli
        4:  lambda A, B: R[A] & R[B],                # banr
        5:  lambda A, B: R[A] & B,                   # bani
        6:  lambda A, B: R[A] | R[B],                # borr
        7:  lambda A, B: R[A] | B,                   # bori
        8:  lambda A, _: R[A],                       # setr
        9:  lambda A, _: A,                          # seti
        10: lambda A, B: 1 if A > R[B] else 0,       # gtir
        11: lambda A, B: 1 if R[A] > B else 0,       # gtri
        12: lambda A, B: 1 if R[A] > R[B] else 0,    # gtrr
        13: lambda A, B: 1 if A == R[B] else 0,      # eqir
        14: lambda A, B: 1 if R[A] == B else 0,      # eqri
        15: lambda A, B: 1 if R[A] == R[B] else 0,   # eqrr
    }
    R[C] = operations[ins](A, B)
    return R


def is_valid_operation(A, B, C, input_R, expected_R) -> bool:
    count = 0
    for i in range(16):
        R = program(input_R, i, A, B, C)
        if R == expected_R:
            count += 1
        if count >= 3:
            return True
    return False

def chek_samples(samples) -> int:
    count = 0
    for sample in samples:
        input_R = sample[0]
        _, A, B, C = sample[1]
        expected_R = sample[2]
        if is_valid_operation(A, B, C, input_R, expected_R):
            count += 1
    return count

def do_part_1() -> bool:
    logger.info("Part 1")
    lines: list[str] = read_file("data/input.txt")
    samples = parse_input(lines)
    count = chek_samples(samples)
    logger.info(f"{count} samples behave like three or more opcodes")
    return count == 614
