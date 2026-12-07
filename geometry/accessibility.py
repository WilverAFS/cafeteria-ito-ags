"""Máscaras transitables y validación de conectividad mediante BFS."""

from collections import deque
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
    mask[area.y : area.bottom, area.x : area.right] = value


def build_walkable_mask(
    layout: CafeteriaLayout,
    tables: list[Table] = [],
    furniture: FurnitureEvaluation | None = None,
    queue: QueueLayout | None = None,
) -> np.ndarray:
    """Construye una máscara True para el espacio libre físicamente transitable."""
    mask = np.ones((layout.bounds.height, layout.bounds.width), dtype=bool)
    for obstacle in layout.obstacles:
        _paint(mask, obstacle.area, False)
    for table in tables:
        if table.active:
            _paint(mask, table.area, False)
    if furniture is not None:
        for chair in furniture.usable_chairs:
            _paint(mask, chair.physical_area, False)
    if queue is not None:
        for block in queue.blocks:
            _paint(mask, block, False)
    return mask


def clearance_mask(walkable: np.ndarray, width: int) -> np.ndarray:
    """Marca centros donde cabe un cuadrado transitable de `width` celdas."""
    if width <= 0:
        raise ValueError("El ancho debe ser positivo")
    height, columns = walkable.shape
    result = np.zeros_like(walkable, dtype=bool)
    before = width // 2
    after = width - before
    for y in range(before, height - after + 1):
        for x in range(before, columns - after + 1):
            window = walkable[y - before : y + after, x - before : x + after]
            result[y, x] = bool(window.all())
    return result


def _neighbors(point: tuple[int, int], shape: tuple[int, int]):
    x, y = point
    height, width = shape
    for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
        if 0 <= nx < width and 0 <= ny < height:
            yield nx, ny


def reachable_points(
    navigable: np.ndarray,
    starts: set[tuple[int, int]],
) -> set[tuple[int, int]]:
    queue = deque(point for point in starts if navigable[point[1], point[0]])
    visited = set(queue)
    while queue:
        current = queue.popleft()
        for neighbor in _neighbors(current, navigable.shape):
            if neighbor not in visited and navigable[neighbor[1], neighbor[0]]:
                visited.add(neighbor)
                queue.append(neighbor)
    return visited


def _points_in_area(area: Rectangle, mask: np.ndarray) -> set[tuple[int, int]]:
    return {
        (x, y)
        for y in range(max(0, area.y), min(mask.shape[0], area.bottom))
        for x in range(max(0, area.x), min(mask.shape[1], area.right))
        if mask[y, x]
    }


def main_aisle_seed_points(
    layout: CafeteriaLayout, navigable: np.ndarray
) -> set[tuple[int, int]]:
    points: set[tuple[int, int]] = set()
    for aisle in layout.main_aisles:
        points.update(_points_in_area(aisle.area, navigable))
    return points


def chair_access_area(chair: Chair) -> Rectangle:
    """Devuelve una franja de una celda frente al extremo funcional de la silla."""
    area = chair.functional_area
    if chair.side == Side.NORTH:
        return Rectangle(area.x, area.y - 1, area.width, 1)
    if chair.side == Side.SOUTH:
        return Rectangle(area.x, area.bottom, area.width, 1)
    if chair.side == Side.WEST:
        return Rectangle(area.x - 1, area.y, 1, area.height)
    return Rectangle(area.right, area.y, 1, area.height)


def main_aisle_continuous(
    layout: CafeteriaLayout,
    walkable: np.ndarray,
) -> bool:
    """Comprueba que las puertas exteriores estén unidas por el pasillo libre."""
    primary = np.zeros_like(walkable, dtype=bool)
    for aisle in layout.main_aisles:
        _paint(primary, aisle.area, True)
    primary &= walkable
    external_doors = [door for door in layout.doors if door.external]
    if len(external_doors) < 2:
        return False
    starts = _points_in_area(external_doors[0].clearance_area, primary)
    reached = reachable_points(primary, starts)
    return all(
        bool(reached & _points_in_area(door.clearance_area, primary))
        for door in external_doors[1:]
    )


def evaluate_accessibility(
    layout: CafeteriaLayout,
    tables: list[Table],
    furniture: FurnitureEvaluation,
    queue_layout: QueueLayout | None = None,
) -> AccessibilityEvaluation:
    """Valida acceso de 70 cm desde cada silla hasta el pasillo principal."""
    result = AccessibilityEvaluation()
    walkable = build_walkable_mask(layout, tables, furniture, queue_layout)
    width = cm_to_cells(SECONDARY_AISLE_WIDTH_CM)
    navigable = clearance_mask(walkable, width)
    starts = main_aisle_seed_points(layout, navigable)
    reached = reachable_points(navigable, starts)
    result.main_aisle_connected = main_aisle_continuous(layout, walkable)
    if not result.main_aisle_connected:
        result.violations.append("El pasillo principal está interrumpido")

    for chair in furniture.usable_chairs:
        access = chair_access_area(chair)
        candidates = _points_in_area(access, navigable)
        if candidates & reached:
            result.accessible_chairs.append(chair)
        else:
            result.inaccessible_chairs.append(chair)
            result.violations.append(
                f"Silla {chair.side.value} de mesa {chair.table_index} sin acceso secundario"
            )
    return result
