from global_utils.utils import read_file
from global_utils.logger import logger


def parse_input(lines):
    i = 0
    samples = []
    while i + 2 < len(lines) and lines[i].startswith("Before:"):
        samples.append((
            [int(x) for x in lines[i][9:-1].split(", ")],
            [int(x) for x in lines[i + 1].split(" ")],
            [int(x) for x in lines[i + 2][9:-1].split(", ")],
        ))
        i += 4
    test_program = [
        [int(x) for x in line.split()]
        for line in lines[i:]
        if line.strip()
    ]
    return samples, test_program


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


def get_vallid_operations(A, B, C, input_R, expected_R) -> set:
    valid_operations = set()
    for opcode in range(16):
        R = program(input_R, opcode, A, B, C)
        if R == expected_R:
            valid_operations.add(opcode)
    return valid_operations


def solve_opcodes(samples) -> dict[int, int]:
    candidates = {op: set(range(16)) for op in range(16)}

    for input_R, (opcode, A, B, C), expected_R in samples:
        candidates[opcode] &= get_vallid_operations(A, B, C, input_R, expected_R)

    op_transform: dict[int] = dict()
    while len(op_transform) < 16:
        for opcode, possible in candidates.items():
            if opcode in op_transform:
                continue
            if len(possible) == 1:
                real_op = possible.pop()
                op_transform[opcode] = real_op
                for other_op, other_set in candidates.items():
                    if other_op != opcode:
                        other_set.discard(real_op)
    return op_transform


def run_test_program(test_program, op_transform) -> list[int]:
    R = [0, 0, 0, 0]
    for opcode, A, B, C in test_program:
        R = program(R, op_transform[opcode], A, B, C)
    return R


def do_part_2() -> bool:
    logger.info("Part 2")
    lines: list[str] = read_file("data/input.txt")
    samples, test_program = parse_input(lines)
    op_transform = solve_opcodes(samples)
    logger.info(f"opcode mapping: {op_transform}")
    R = run_test_program(test_program, op_transform)
    logger.info(f"final registers: {R}, R[0] = {R[0]}")
    return True
