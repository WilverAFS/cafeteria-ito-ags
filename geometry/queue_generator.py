"""Generación y validación de configuraciones de la fila."""

from collections.abc import Iterable

from config import QUEUE_BLOCK_COUNT, QUEUE_BLOCK_SIDE_CM, cm_to_cells
from geometry.collision import intersects_any
from geometry.layout import CafeteriaLayout
from models.queue import QueueLayout
from models.rectangle import Rectangle

DIRECTIONS = ((1, 0), (-1, 0), (0, 1), (0, -1))


def _normalize(points: set[tuple[int, int]]) -> tuple[tuple[int, int], ...]:
    min_x = min(x for x, _ in points)
    min_y = min(y for _, y in points)
    return tuple(sorted((x - min_x, y - min_y) for x, y in points))


def generate_path_shapes() -> tuple[tuple[tuple[int, int], ...], ...]:
    """Genera todas las trayectorias únicas de cuatro bloques en una retícula."""
    shapes: set[tuple[tuple[int, int], ...]] = set()

    def extend(path: tuple[tuple[int, int], ...]) -> None:
        if len(path) == QUEUE_BLOCK_COUNT:
            points = set(path)
            layout = _layout_from_unit_points(points)
            if layout.is_path():
                shapes.add(_normalize(points))
            return
        x, y = path[-1]
        for dx, dy in DIRECTIONS:
            candidate = (x + dx, y + dy)
            if candidate not in path:
                extend((*path, candidate))

    extend(((0, 0),))
    return tuple(sorted(shapes))


def _layout_from_unit_points(points: Iterable[tuple[int, int]]) -> QueueLayout:
    return QueueLayout(tuple(Rectangle(x, y, 1, 1) for x, y in points))


def place_shape(shape: tuple[tuple[int, int], ...], origin_x: int, origin_y: int) -> QueueLayout:
    side = cm_to_cells(QUEUE_BLOCK_SIDE_CM)
    return QueueLayout(tuple(
        Rectangle(origin_x + x * side, origin_y + y * side, side, side)
        for x, y in shape
    ))


def endpoint_touches_counter(queue: QueueLayout, counter: Rectangle) -> bool:
    return any(endpoint.touches_or_intersects(counter) for endpoint in queue.endpoints())


def queue_touches_main_aisle(queue: QueueLayout, layout: CafeteriaLayout) -> bool:
    return any(
        block.touches_or_intersects(aisle.area)
        for block in queue.blocks
        for aisle in layout.main_aisles
    )


def validate_queue(
    queue: QueueLayout,
    layout: CafeteriaLayout,
    counter: Rectangle,
    extra_forbidden: tuple[Rectangle, ...] = (),
) -> list[str]:
    violations: list[str] = []
    if not queue.is_path():
        violations.append("La fila no es una trayectoria válida de cuatro bloques")
        return violations
    if any(not block.is_inside(layout.bounds) for block in queue.blocks):
        violations.append("La fila sale de los límites")
    forbidden = (
        *(obstacle.area for obstacle in layout.obstacles if obstacle.area != counter),
        *(door.clearance_area for door in layout.doors),
        *(aisle.area for aisle in layout.main_aisles),
        *extra_forbidden,
    )
    if any(intersects_any(block, forbidden) for block in queue.blocks):
        violations.append("La fila invade una región no permitida")
    if any(block.intersects(counter) for block in queue.blocks):
        violations.append("La fila invade el mostrador")
    if not endpoint_touches_counter(queue, counter):
        violations.append("Un extremo de la fila debe llegar al mostrador")
    if not queue_touches_main_aisle(queue, layout):
        violations.append("La fila no se conecta con el pasillo principal")
    return violations


def generate_valid_queues(
    layout: CafeteriaLayout,
    counter: Rectangle,
    extra_forbidden: tuple[Rectangle, ...] = (),
) -> list[QueueLayout]:
    """Desplaza las formas por el plano y conserva las configuraciones válidas."""
    side = cm_to_cells(QUEUE_BLOCK_SIDE_CM)
    valid: list[QueueLayout] = []
    seen: set[tuple[Rectangle, ...]] = set()
    for shape in generate_path_shapes():
        shape_width = (max(x for x, _ in shape) + 1) * side
        shape_height = (max(y for _, y in shape) + 1) * side
        for y in range(0, layout.bounds.height - shape_height + 1):
            for x in range(0, layout.bounds.width - shape_width + 1):
                queue = place_shape(shape, x, y)
                key = tuple(sorted(queue.blocks, key=lambda item: (item.x, item.y)))
                if key not in seen and not validate_queue(queue, layout, counter, extra_forbidden):
                    seen.add(key)
                    valid.append(queue)
    return valid
