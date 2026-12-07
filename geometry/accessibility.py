"""Máscaras transitables y conectividad mediante BFS."""
from dataclasses import dataclass, field
import numpy as np
from config import SECONDARY_AISLE_WIDTH_CM, cm_to_cells
from geometry.furniture import FurnitureEvaluation
from geometry.layout import CafeteriaLayout
from models.chair import Chair, Side
from models.queue import QueueLayout
from models.rectangle import Rectangle
from models.table import Table

@dataclass
class AccessibilityEvaluation:
    accessible_chairs: list[Chair] = field(default_factory=list)
    inaccessible_chairs: list[Chair] = field(default_factory=list)
    violations: list[str] = field(default_factory=list)
    main_aisle_connected: bool = False

def _paint(mask: np.ndarray, area: Rectangle, value: bool) -> None:
    mask[max(0,area.y):max(0,area.bottom), max(0,area.x):max(0,area.right)] = value

def build_walkable_mask(layout, tables=None, furniture=None, queue=None):
    mask = np.ones((layout.bounds.height, layout.bounds.width), dtype=bool)
    for obstacle in layout.obstacles: _paint(mask, obstacle.area, False)
    for table in tables or []:
        if table.active: _paint(mask, table.area, False)
    if furniture:
        for chair in furniture.usable_chairs: _paint(mask, chair.physical_area, False)
    if queue:
        for block in queue.blocks: _paint(mask, block, False)
    return mask

def clearance_mask(walkable: np.ndarray, width: int) -> np.ndarray:
    """Máscara vectorizada: elimina el doble bucle Python de la Etapa 3.

    Suma integral (imagen integral): la suma de cada ventana de `width` x
    `width` se obtiene con cuatro lecturas, sin recorrer la ventana.
    """
    if width <= 0: raise ValueError("El ancho debe ser positivo")
    result = np.zeros_like(walkable, dtype=bool)
    if width > min(walkable.shape): return result
    padded = np.zeros((walkable.shape[0] + 1, walkable.shape[1] + 1), dtype=np.int32)
    padded[1:, 1:] = walkable
    integral = np.cumsum(np.cumsum(padded, axis=0), axis=1)
    sums = (
        integral[width:, width:]
        - integral[:-width, width:]
        - integral[width:, :-width]
        + integral[:-width, :-width]
    )
    valid_windows = sums == width * width
    before = width // 2
    result[before:before+valid_windows.shape[0], before:before+valid_windows.shape[1]] = valid_windows
    return result

def _area_mask(shape, area):
    """Máscara booleana de un rectángulo recortado a la cuadrícula."""
    mask = np.zeros(shape, dtype=bool)
    y0, y1 = max(0, area.y), min(shape[0], area.bottom)
    x0, x1 = max(0, area.x), min(shape[1], area.right)
    if y1 > y0 and x1 > x0:
        mask[y0:y1, x0:x1] = True
    return mask


def _mask_any(mask, area):
    """True si alguna celda de `area` (recortada) está marcada en `mask`."""
    y0, y1 = max(0, area.y), min(mask.shape[0], area.bottom)
    x0, x1 = max(0, area.x), min(mask.shape[1], area.right)
    return y1 > y0 and x1 > x0 and bool(mask[y0:y1, x0:x1].any())


def reachable_points(navigable, seeds):
    """Celdas alcanzables desde `seeds`: devuelve una máscara booleana.

    Recorrido en profundidad sobre una cuadrícula con borde de relleno y
    arreglos de bytes, sin conjuntos de tuplas ni indexado escalar de
    numpy: en la cuadrícula de 200 x 280 celdas el BFS original tardaba
    ~80 ms por evaluación y dominaba el tiempo del AGS. `seeds` puede ser
    una máscara o puntos (x, y).
    """
    height, width = navigable.shape
    padded_width = width + 2
    nav = np.zeros((height + 2, padded_width), dtype=np.uint8)
    nav[1:-1, 1:-1] = navigable
    nav_flat = nav.tobytes()
    visited = bytearray((height + 2) * padded_width)
    if isinstance(seeds, np.ndarray):
        ys, xs = np.nonzero(seeds & navigable)
        stack = [int(y + 1) * padded_width + int(x + 1) for y, x in zip(ys, xs)]
    else:
        stack = [
            (y + 1) * padded_width + (x + 1)
            for x, y in seeds
            if 0 <= x < width and 0 <= y < height and navigable[y, x]
        ]
    for pos in stack:
        visited[pos] = 1
    while stack:
        pos = stack.pop()
        nxt = pos - 1
        if nav_flat[nxt] and not visited[nxt]:
            visited[nxt] = 1
            stack.append(nxt)
        nxt = pos + 1
        if nav_flat[nxt] and not visited[nxt]:
            visited[nxt] = 1
            stack.append(nxt)
        nxt = pos - padded_width
        if nav_flat[nxt] and not visited[nxt]:
            visited[nxt] = 1
            stack.append(nxt)
        nxt = pos + padded_width
        if nav_flat[nxt] and not visited[nxt]:
            visited[nxt] = 1
            stack.append(nxt)
    reached = (
        np.frombuffer(bytes(visited), dtype=np.uint8)
        .reshape(height + 2, padded_width)[1:-1, 1:-1]
        .astype(bool)
    )
    return reached


def main_aisle_seed_points(layout, navigable):
    seeds = np.zeros_like(navigable)
    for aisle in layout.main_aisles:
        seeds |= _area_mask(navigable.shape, aisle.area)
    return seeds & navigable


def chair_access_area(chair):
    a = chair.functional_area
    if chair.side == Side.NORTH: return Rectangle(a.x, a.y-1, a.width, 1)
    if chair.side == Side.SOUTH: return Rectangle(a.x, a.bottom, a.width, 1)
    if chair.side == Side.WEST: return Rectangle(a.x-1, a.y, 1, a.height)
    return Rectangle(a.right, a.y, 1, a.height)


def main_aisle_continuous(layout, walkable):
    primary = np.zeros_like(walkable, dtype=bool)
    for aisle in layout.main_aisles:
        primary |= _area_mask(walkable.shape, aisle.area)
    primary &= walkable
    doors = [d for d in layout.doors if d.external]
    if len(doors) < 2:
        return False
    first = _area_mask(walkable.shape, doors[0].clearance_area) & primary
    if not first.any():
        return False
    reached = reachable_points(primary, first)
    return all(
        (reached & _area_mask(walkable.shape, d.clearance_area) & primary).any()
        for d in doors[1:]
    )


def evaluate_accessibility(layout, tables, furniture, queue_layout=None):
    result = AccessibilityEvaluation()
    walkable = build_walkable_mask(layout, tables, furniture, queue_layout)
    navigable = clearance_mask(walkable, cm_to_cells(SECONDARY_AISLE_WIDTH_CM))
    reached = reachable_points(navigable, main_aisle_seed_points(layout, navigable))
    result.main_aisle_connected = main_aisle_continuous(layout, walkable)
    if not result.main_aisle_connected:
        result.violations.append("El pasillo principal está interrumpido")
    for chair in furniture.usable_chairs:
        if _mask_any(reached, chair_access_area(chair)):
            result.accessible_chairs.append(chair)
        else:
            result.inaccessible_chairs.append(chair)
            result.violations.append(f"Silla {chair.side.value} de mesa {chair.table_index} sin acceso secundario")
    return result
