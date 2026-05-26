from collections import deque
from global_utils.utils import read_file
from global_utils.logger import logger
from src.constants.constants import plus_directions

class Unit:
    def __init__(self, kind: str, y: int, x: int, ap: int = 3, hp: int = 200) -> None:
        self.kind = kind
        self.y = y
        self.x = x
        self.hp = hp
        self.ap = ap

    @property
    def pos(self) -> tuple[int, int]:
        return (self.y, self.x)

    @property
    def dead(self) -> bool:
        return self.hp <= 0

def parse_input(lines: list[str], elf_ap: int = 3) -> tuple[list[list[str]], list[Unit]]:
    grid: list[list[str]] = []
    units: list[Unit] = []
    for y, line in enumerate(lines):
        row = list(line)
        for x, ch in enumerate(row):
            if ch == "G":
                units.append(Unit("G", y, x, ap=3))
                row[x] = "."
            elif ch == "E":
                units.append(Unit("E", y, x, ap=elf_ap))
                row[x] = "."
        grid.append(row)
    return grid, units

def bfs(start: tuple[int, int], grid: list[list[str]], blocked: set) -> dict:
    dist: dict[tuple[int, int], int] = {start: 0}
    q: deque[tuple[int, int]] = deque([start])
    while q:
        y, x = q.popleft()
        d = dist[(y, x)]
        for dy, dx in plus_directions:
            ny, nx = y + dy, x + dx
            if (ny, nx) in dist or grid[ny][nx] != "." or (ny, nx) in blocked:
                continue
            dist[(ny, nx)] = d + 1
            q.append((ny, nx))
    return dist


def get_adjacent_enemies(unit: Unit, units: list[Unit]) -> list[Unit]:
    enemies: list[Unit] = []
    for u in units:
        if u.dead or u.kind == unit.kind:
            continue
        if abs(u.y - unit.y) + abs(u.x - unit.x) == 1:
            enemies.append(u)
    return enemies


def move(unit: Unit, units: list[Unit], enemies: list[Unit], grid: list[list[str]]) -> None:
    """Take one step toward the nearest reachable square in range of any enemy.
    Reading-order tie-break on both the chosen destination and the first step."""
    # Squares "in range" of any enemy: open and not currently occupied.
    # Set comprehension (no `:` before `for`) -> set of (y, x) tuples for O(1) membership lookup.
    occ_all: set[tuple[int, int]] = {u.pos for u in units if not u.dead}
    targets: set[tuple[int, int]] = set()

    for e in enemies:
        for dy, dx in plus_directions:
            ny, nx = e.y + dy, e.x + dx
            if grid[ny][nx] == "." and (ny, nx) not in occ_all:
                targets.add((ny, nx))

    blocked = occ_all - {unit.pos}
    dist_from_unit = bfs(unit.pos, grid, blocked)
    reachable = [(dist_from_unit[t], t) for t in targets if t in dist_from_unit]
    if not reachable:
        return
    min_d = min(d for d, _ in reachable)
    chosen = min(t for d, t in reachable if d == min_d)
    # Walk back from chosen to pick the first step. Tie-break by (y, x)
    # explicitly so the result doesn't depend on the order of plus_directions.
    dist_from_chosen = bfs(chosen, grid, blocked)
    candidates: list[tuple[int, int, int]] = []
    for dy, dx in plus_directions:
        ny, nx = unit.y + dy, unit.x + dx
        d = dist_from_chosen.get((ny, nx))
        if d is not None:
            candidates.append((d, ny, nx))
    if not candidates:
        return
    _, ny, nx = min(candidates)
    unit.y, unit.x = ny, nx


def attack(unit: Unit, adj: list[Unit]) -> Unit | None:
    """Strike the lowest-HP adjacent enemy (reading-order tiebreak).
    Returns the target if this attack killed it, else None."""
    target = min(adj, key=lambda e: (e.hp, e.y, e.x))
    target.hp -= unit.ap
    return target if target.dead else None


def take_turn(unit: Unit, units: list[Unit], grid: list[list[str]]) -> str:
    """Execute one unit's turn. Returns:
    - "no_targets" if combat must end (no enemies remain),
    - "killed_elf" if the attack killed an elf,
    - "ok"        otherwise.
    """
    enemies = [u for u in units if not u.dead and u.kind != unit.kind]
    if not enemies:
        return "no_targets"

    adj = get_adjacent_enemies(unit, units)
    if not adj:
        move(unit, units, enemies, grid)
        adj = get_adjacent_enemies(unit, units)

    if adj:
        killed = attack(unit, adj)
        if killed is not None and killed.kind == "E":
            return "killed_elf"
    return "ok"


def run_combat(
    grid: list[list[str]],
    units: list[Unit],
    abort_on_elf_death: bool = False,
) -> tuple[int | None, int]:
    """Run combat to completion. Returns (outcome, full_rounds).
    If abort_on_elf_death is True and any elf dies, returns (None, full_rounds)."""
    rounds = 0
    while True:
        # Reading order = top-to-bottom, then left-to-right -> sort by (y, x).
        units.sort(key=lambda u: (u.y, u.x))
        for unit in units:
            if unit.dead:
                continue
            result = take_turn(unit, units, grid)
            if result == "no_targets":
                total_hp = sum(u.hp for u in units if not u.dead)
                return rounds * total_hp, rounds
            if result == "killed_elf" and abort_on_elf_death:
                return None, rounds
        rounds += 1


def do_part_1() -> bool:
    logger.info("Part 1")
    lines: list[str] = read_file("data/input.txt")
    grid, units = parse_input(lines)
    outcome, rounds = run_combat(grid, units)
    logger.info(f"Combat ends after {rounds} full rounds, outcome: {outcome}")
    return outcome == 206720
