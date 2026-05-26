# Day 8: Memory Maneuver

## Two approaches

This exercise has two implementations to illustrate different design trade-offs.

### Approach 1: Single-pass (`part1.py`, `part2.py`)

Each function traverses the flat number list **and** computes the result in one recursive pass. Parsing and computation are interleaved — `numbers.pop(0)` both advances the pointer and feeds the logic.

- **Pros:** Compact, less memory (no intermediate tree), slightly faster.
- **Cons:** Parsing and logic are coupled. You can't reuse the traversal for a different operation without duplicating the parsing code.

### Approach 2: Parse then compute (`_part1.py`, `_part2.py`)

Separates the work into two steps:

1. **`parse_tree(numbers)`** — builds a tree (nested dict with `children` and `metadata`).
2. **`sum_metadata(node)`** / **`node_value(node)`** — walks the tree and computes the answer.

- **Pros:** Each function has a single responsibility (SRP). `parse_tree` is written once and reused by both parts. Adding a new computation over the tree requires zero changes to parsing.
- **Cons:** Uses more memory (the full tree lives in memory), two passes instead of one.

### Why both?

Approach 1 is the pragmatic "get it done" solution — perfectly valid for a puzzle.
Approach 2 demonstrates how applying the **Single Responsibility Principle** makes code more reusable, testable, and easier to extend. In a real codebase, approach 2 scales better as requirements grow.
