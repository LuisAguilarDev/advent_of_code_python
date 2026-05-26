# Day 13: Mine Cart Madness

## The trick: complex numbers as 2D vectors

A 2D point `(x, y)` and a 2D direction `(dx, dy)` are both just pairs of numbers, so we can store them as a single Python `complex`:

```
position  = x + y*j
direction = dx + dy*j
```

Moving one step is then a single addition:

```python
cart[0] += cart[1]   # position += direction
```

No `(nx, ny) = (x + dx, y + dy)`, no tuple unpacking, no separate `x` / `y` variables to keep in sync.

## Y grows downward

The grid is read top-to-bottom, so `y` increases as you go **down**. That flips the usual mental model of rotation:

| Multiply direction by | Math (y-up) | Grid (y-down) — what we use |
|---|---|---|
| `1j`  | counter-clockwise | **clockwise → right turn**  |
| `-1j` | clockwise         | **counter-clockwise → left turn** |

Quick sanity check (right-turn = `* 1j`):

```
right  ( 1)  *  1j  =   1j  = down   ✓
down   ( 1j) *  1j  =  -1   = left   ✓
left   (-1)  *  1j  =  -1j  = up     ✓
up     (-1j) *  1j  =   1   = right  ✓
```

## Intersections become a one-liner

At every `+`, a cart turns left, then straight, then right, then repeats. With complex directions that's just three multipliers cycled in order:

```python
INTERSECTION_TURN = [-1j, 1, 1j]   # left, straight, right

cart[1] *= INTERSECTION_TURN[cart[2] % 3]
cart[2] += 1
```

No `LEFT_TURN` / `RIGHT_TURN` lookup tables, no `if/elif/else`.

## Curves are reflections, not rotations

`/` and `\` are **not** pure rotations — a single multiplication can't represent them, because the same curve sends different incoming directions to differently-rotated outputs. They are reflections of the direction vector:

```
"/"  :  (dx, dy)  ->  (-dy, -dx)     right <-> up,   left <-> down
"\\" :  (dx, dy)  ->  ( dy,  dx)     right <-> down, left <-> up
```

Which on a complex `d = dx + dy*j` is:

```python
CURVE_TURN = {
    "/":  lambda d: complex(-d.imag, -d.real),
    "\\": lambda d: complex( d.imag,  d.real),
}
```

## Sorting in reading order

"Reading order" means top-to-bottom, then left-to-right — i.e. sort by `y` first, then `x`:

```python
carts.sort(key=lambda c: (c[0].imag, c[0].real))
```

## Why this is a simplification

The naive version of this puzzle juggles four parallel structures: a `(dx, dy)` direction tuple, a `DIRECTIONS` arrow→vector dict, a `LEFT_TURN` / `RIGHT_TURN` rotation map, and `(x, y)` position tuples that have to be unpacked everywhere. With complex numbers, one value carries both components, movement is `+=`, the intersection cycle is a 3-element list, and there are no manual rotation tables — the math primitive does the work.
