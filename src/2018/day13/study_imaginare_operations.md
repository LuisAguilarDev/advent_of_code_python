# Estudio: Números imaginarios y `complex` en Python

Documentación completa sobre números imaginarios, su utilidad práctica, y cómo usarlos con el tipo `complex` de Python — especialmente útil para problemas de Advent of Code que involucran movimiento, rotaciones y geometría 2D.

---

## 1. ¿Qué es un número imaginario?

Un **número imaginario** es un múltiplo de la unidad imaginaria `i` (en Python: `1j`), donde:

```
i² = -1
```

Esa simple definición — "el número cuyo cuadrado es -1" — históricamente parecía absurda (de ahí el nombre "imaginario", acuñado de forma despectiva por Descartes). Pero resultó ser una de las herramientas más útiles de la matemática.

Un **número complejo** es la suma de una parte real y una imaginaria:

```
z = a + b·i        donde a, b ∈ ℝ
```

- `a` se llama **parte real** (`z.real`)
- `b` se llama **parte imaginaria** (`z.imag`)

En Python:

```python
z = 3 + 4j        # python usa 'j' en vez de 'i' (convención de ingenieros)
z.real            # 3.0
z.imag            # 4.0
```

---

## 2. ¿Por qué son útiles?

La razón profunda: **un número complejo encapsula simultáneamente una posición 2D y una transformación 2D.** Eso permite reemplazar tuplas `(x, y)`, matrices de rotación y trigonometría por una sola operación aritmética.

Aplicaciones reales:

| Área | Uso de complejos |
|---|---|
| Procesamiento de señales | Transformada de Fourier, FFT |
| Electrónica | Impedancia AC, fasores |
| Mecánica cuántica | Función de onda |
| Gráficos por computadora | Rotaciones, fractales (Mandelbrot) |
| Geometría computacional | Plano 2D, rotaciones, reflexiones |
| **Advent of Code** | Grids, movimiento, rotaciones, laberintos |

---

## 3. El plano complejo

Un número complejo `z = a + b·j` se puede dibujar como un punto en el plano:

```
        imag
         │
       3 ┤      • (2 + 3j)
       2 ┤
       1 ┤
       0 ┼────┬────┬────┬─── real
        -1   0    1    2    3
```

- **Eje X** = parte real
- **Eje Y** = parte imaginaria

En problemas de grids (como AoC), se suele usar la convención **y crece hacia abajo**, así que:

```python
DIRECTIONS = {
    "^": -1j,   # arriba   (y disminuye)
    "v":  1j,   # abajo    (y aumenta)
    "<": -1,    # izquierda
    ">":  1,    # derecha
}
```

---

## 4. Operaciones básicas y su significado geométrico

### 4.1 Suma y resta — traslación

```python
(2 + 3j) + (1 + 1j) == 3 + 4j
```

Geométricamente, sumar dos complejos es **trasladar** un punto por el vector del otro. Por eso `posicion + direccion` te da la siguiente posición:

```python
pos = 5 + 5j
pos += 1j         # se mueve "hacia abajo"
# pos == 5 + 6j
```

### 4.2 Multiplicación — rotación + escalado

Esta es **la operación clave**. Multiplicar dos complejos:

- Suma sus ángulos (rotación)
- Multiplica sus módulos (escalado)

Casos especiales fundamentales:

| Multiplicar por | Efecto geométrico |
|---|---|
| `1` | sin cambio (rotación de 0°) |
| `-1` | rotación de 180° |
| `1j` | rotación de 90° antihoraria (en y-down: **horaria**) |
| `-1j` | rotación de 90° horaria (en y-down: **antihoraria**) |
| `k` (real) | escala por `k` sin rotar |
| `e^(iθ)` | rotación pura por `θ` radianes |

Ejemplo en AoC: girar a la derecha en una cuadrícula con `y` hacia abajo.

```python
direccion = 1            # mirando a la derecha (>)
direccion *= 1j          # ahora apunta hacia abajo (v)
direccion *= 1j          # izquierda (<)
direccion *= 1j          # arriba (^)
direccion *= 1j          # derecha de nuevo
```

Esto reemplaza un `if/elif` enorme con cuatro casos de rotación.

### 4.3 Conjugación — reflexión sobre el eje X

```python
(3 + 4j).conjugate()     # (3-4j)
```

`z.conjugate()` invierte el signo de la parte imaginaria:

```
  a + b·j → a - b·j
```

Geométricamente: **refleja el punto sobre el eje real**.

| `z` | `z.conjugate()` |
|---|---|
| `1 + 2j` | `1 - 2j` |
| `3` (real) | `3` (sin cambio) |
| `5j` (imaginario puro) | `-5j` |

**OJO:** la conjugación NO es lo mismo que un giro de 180°:

| operación | efecto sobre `(a, b)` |
|---|---|
| `z.conjugate()` | `(a, -b)` ← refleja sobre eje X |
| `-z` (180°) | `(-a, -b)` ← rota 180° |

Ejemplo: `>` (1, 0):
- `conjugate` → `(1, 0)` sigue siendo `>`
- `180°` → `(-1, 0)` se convierte en `<`

### 4.4 División

```python
(1 + 2j) / (1 + 1j) == 1.5 + 0.5j
```

Geométricamente: divide los módulos y resta los ángulos. Útil para "deshacer" una rotación o calcular ángulos relativos.

### 4.5 Módulo (magnitud) — `abs(z)`

```python
abs(3 + 4j) == 5.0       # teorema de pitagoras
```

`abs(z)` es la distancia desde el origen. Equivale a `sqrt(z.real**2 + z.imag**2)`.

Útil para distancias euclidianas:

```python
distancia = abs(p1 - p2)
```

Y para distancia Manhattan (no es `abs`, pero es similar):

```python
def manhattan(z):
    return abs(z.real) + abs(z.imag)
```

### 4.6 Argumento (fase) — `cmath.phase(z)`

```python
import cmath
cmath.phase(1 + 1j)      # 0.7853981633974483 (= π/4 radianes = 45°)
```

Es el ángulo del vector con respecto al eje X.

---

## 5. Forma polar

Todo complejo se puede escribir como:

```
z = r · e^(iθ) = r·(cos θ + i·sin θ)
```

donde `r = abs(z)` y `θ = phase(z)`.

```python
import cmath
r, theta = cmath.polar(3 + 4j)        # (5.0, 0.927...)
z = cmath.rect(r, theta)              # vuelve a 3+4j
```

La **identidad de Euler** (`e^(iπ) + 1 = 0`) es el caso particular cuando `r=1` y `θ=π`. Es lo que conecta exponenciales, trigonometría y complejos.

---

## 6. Patrones comunes en AoC

### 6.1 Direcciones cardinales y diagonales

```python
# Solo cardinales
DIRS_4 = [1, -1, 1j, -1j]

# Cardinales + diagonales
DIRS_8 = [
    1, -1, 1j, -1j,
    1+1j, 1-1j, -1+1j, -1-1j,
]
```

### 6.2 BFS sobre un grid

```python
from collections import deque

start = 0 + 0j
visited = {start}
queue = deque([(start, 0)])

while queue:
    pos, dist = queue.popleft()
    if pos == goal:
        return dist
    for d in DIRS_4:
        new = pos + d
        if new not in walls and new not in visited:
            visited.add(new)
            queue.append((new, dist + 1))
```

Sin tuplas `(x, y)`, sin `dx, dy`. La aritmética compleja hace todo.

### 6.3 Girar a la derecha / izquierda (en y-down)

```python
direccion = 1           # >
right = direccion * 1j  # v
left  = direccion * -1j # ^
back  = direccion * -1  # <
```

### 6.4 Reflexiones sobre diagonales (día 13: curvas)

```python
# "/"  refleja sobre la antidiagonal: (a, b) -> (-b, -a)
reflejado_slash = -1j * d.conjugate()

# "\\"  refleja sobre la diagonal:    (a, b) -> (b, a)
reflejado_backslash = 1j * d.conjugate()
```

La explicación matemática: una reflexión sobre una recta a ángulo `θ` se escribe como `e^(2iθ) · z.conjugate()`:

- `\` está a 45° → `e^(i·90°) = 1j` → `1j * z.conjugate()`
- `/` está a -45° → `e^(-i·90°) = -1j` → `-1j * z.conjugate()`

### 6.5 Ordenar por "reading order"

```python
carts.sort(key=lambda c: (c.imag, c.real))   # primero por fila, luego columna
```

### 6.6 Acceder al grid

```python
celda = grid[int(pos.imag)][int(pos.real)]   # fila = imag, columna = real
```

### 6.7 Sets de posiciones

Los complejos son **hashables**, así que se pueden usar como claves de dict o miembros de set:

```python
walls = {1+1j, 2+1j, 1+2j, ...}
if pos in walls: ...
```

---

## 7. Tabla de referencia rápida

| Operación Python | Efecto |
|---|---|
| `a + b` | suma vectorial |
| `a - b` | resta vectorial |
| `z * 1j` | rotar 90° (sentido depende del eje y) |
| `z * -1j` | rotar -90° |
| `z * -1` | rotar 180° |
| `z * cmath.exp(1j*θ)` | rotar `θ` radianes |
| `z.conjugate()` | reflejar sobre eje real |
| `-z.conjugate()` | reflejar sobre eje imaginario |
| `1j * z.conjugate()` | reflejar sobre `y = x` (`\`) |
| `-1j * z.conjugate()` | reflejar sobre `y = -x` (`/`) |
| `abs(z)` | distancia al origen |
| `abs(a - b)` | distancia entre `a` y `b` |
| `cmath.phase(z)` | ángulo en radianes |
| `int(z.real), int(z.imag)` | coordenadas enteras |

---

## 8. Limitaciones y trampas

1. **Comparación de magnitudes:** los complejos **no se pueden ordenar** con `<` o `>`. `1+2j < 3+4j` lanza `TypeError`. Para ordenar usa `key=lambda z: (z.imag, z.real)` o `key=abs`.

2. **Igualdad con flotantes:** las operaciones pueden introducir errores de precisión. Para comparar usa `cmath.isclose(a, b)`.

3. **Conversión a enteros:** `int(z)` falla. Usa `int(z.real)` y `int(z.imag)` por separado.

4. **Hash con flotantes:** `hash(1+2j)` funciona, pero si las posiciones surgen de operaciones inexactas (`0.1+0.2j`), pueden no coincidir con su valor "esperado". Para grids enteros está bien; para geometría continua, redondea primero.

5. **Convenciones del eje Y:** en matemáticas `y` crece hacia arriba; en grids/pantallas `y` crece hacia abajo. Eso invierte el sentido de las rotaciones (multiplicar por `1j` rota a la derecha en y-down, a la izquierda en y-up). Decide qué convención usas y mantenla.

---

## 9. Ejemplo completo: simulación de día 13 (Carts)

Extracto del código real del proyecto:

```python
DIRECTIONS = {"^": -1j, "v": 1j, "<": -1, ">": 1}

CURVE_TURN = {
    "/":  lambda d: -1j * d.conjugate(),  # reflexion sobre antidiagonal
    "\\": lambda d:  1j * d.conjugate(),  # reflexion sobre diagonal
}

INTERSECTION_TURN = [-1j, 1, 1j]   # left, straight, right

def move_cart(cart):
    cart.pos += cart.dir
    track = grid[int(cart.pos.imag)][int(cart.pos.real)]
    if track in CURVE_TURN:
        cart.dir = CURVE_TURN[track](cart.dir)
    elif track == "+":
        cart.dir *= INTERSECTION_TURN[cart.intersections % 3]
        cart.intersections += 1
```

Compáralo con la versión equivalente sin complejos:

```python
DIRECTIONS = {"^": (0,-1), "v": (0,1), "<": (-1,0), ">": (1,0)}

def move_cart(cart):
    cart.x += cart.dx
    cart.y += cart.dy
    track = grid[cart.y][cart.x]
    if track == "/":
        cart.dx, cart.dy = -cart.dy, -cart.dx
    elif track == "\\":
        cart.dx, cart.dy = cart.dy, cart.dx
    elif track == "+":
        if cart.turn == 0:
            cart.dx, cart.dy = cart.dy, -cart.dx
        elif cart.turn == 1:
            pass
        else:
            cart.dx, cart.dy = -cart.dy, cart.dx
        cart.turn = (cart.turn + 1) % 3
```

La versión con complejos es más corta, más fácil de razonar, y elimina toda la trigonometría manual.

---

## 10. Conclusión

Los números complejos no son una curiosidad matemática: son **la herramienta más natural para razonar sobre geometría 2D**. En problemas tipo AoC con grids, movimiento, rotaciones o reflexiones, usar `complex` simplifica drásticamente el código y elimina clases enteras de bugs (signos incorrectos, fórmulas de rotación mal copiadas, etc.).

La regla mental que ayuda:

> **Suma = mover. Multiplicación = rotar. Conjugación = reflejar.**

Con eso ya puedes resolver el 90% de los problemas de geometría discreta.
