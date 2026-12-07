"""Construcción del plano aproximado a partir de la configuración."""

from dataclasses import dataclass

from config import (
    DOORS,
    EXTERNAL_DOOR_CLEARANCE_CM,
    FIXED_OBSTACLES,
    GRID_LENGTH,
    GRID_WIDTH,
    INTERNAL_DOOR_CLEARANCE_CM,
    MAIN_AISLE_SEGMENTS,
    RectConfig,
    cm_to_cells,
)
from models.aisle import AisleSegment
from models.door import Door
from models.obstacle import Obstacle
from models.rectangle import Rectangle


@dataclass(frozen=True)
class CafeteriaLayout:
    bounds: Rectangle
    obstacles: tuple[Obstacle, ...]
    doors: tuple[Door, ...]
    main_aisles: tuple[AisleSegment, ...]


def _rectangle(config: RectConfig) -> Rectangle:
    return Rectangle(
        cm_to_cells(config.x_cm),
        cm_to_cells(config.y_cm),
        cm_to_cells(config.width_cm),
        cm_to_cells(config.height_cm),
    )


def _door_clearance(config: RectConfig) -> Rectangle:
    """Crea un área de seguridad interior según el borde donde está la puerta."""
    door = _rectangle(config)
    clearance_cm = (
        EXTERNAL_DOOR_CLEARANCE_CM
        if config.kind.startswith("external")
        else INTERNAL_DOOR_CLEARANCE_CM
    )
    depth = cm_to_cells(clearance_cm)

    if door.x == 0:  # borde izquierdo
        return Rectangle(0, door.y, depth, max(depth, door.height))
    if door.right == GRID_WIDTH:  # borde derecho
        return Rectangle(GRID_WIDTH - depth, door.y, depth, max(depth, door.height))
    if door.y == 0:  # borde superior
        return Rectangle(door.x, 0, max(depth, door.width), depth)

    # Puertas interiores: rectángulo conservador centrado en la abertura.
    x = max(0, min(door.x - depth // 2, GRID_WIDTH - depth))
    y = max(0, min(door.y - depth // 2, GRID_LENGTH - depth))
    return Rectangle(x, y, depth, depth)


def build_default_layout() -> CafeteriaLayout:
    bounds = Rectangle(0, 0, GRID_WIDTH, GRID_LENGTH)
    obstacles = tuple(
        Obstacle(item.name, item.kind, _rectangle(item)) for item in FIXED_OBSTACLES
    )
    doors = tuple(
        Door(
            name=item.name,
            area=_rectangle(item),
            clearance_area=_door_clearance(item),
            external=item.kind.startswith("external"),
            diners_access=item.kind.endswith("diners"),
        )
        for item in DOORS
    )
    aisles = tuple(
        AisleSegment(item.name, _rectangle(item), primary=True)
        for item in MAIN_AISLE_SEGMENTS
    )
    layout = CafeteriaLayout(bounds, obstacles, doors, aisles)
    validate_layout(layout)
    return layout


def validate_layout(layout: CafeteriaLayout) -> None:
    """Verifica que los elementos configurados permanezcan dentro del plano."""
    for obstacle in layout.obstacles:
        if not obstacle.area.is_inside(layout.bounds):
            raise ValueError(f"Obstáculo fuera del plano: {obstacle.name}")
    for door in layout.doors:
        if not door.area.is_inside(layout.bounds):
            raise ValueError(f"Puerta fuera del plano: {door.name}")
        if not door.clearance_area.is_inside(layout.bounds):
            raise ValueError(f"Área de seguridad fuera del plano: {door.name}")
    for aisle in layout.main_aisles:
        if not aisle.area.is_inside(layout.bounds):
            raise ValueError(f"Pasillo fuera del plano: {aisle.name}")


def main_aisle_is_connected(layout: CafeteriaLayout) -> bool:
    """Comprueba por adyacencia que todos los segmentos formen una red única."""
    if not layout.main_aisles:
        return False
    pending = [layout.main_aisles[0]]
    visited: set[str] = set()
    while pending:
        current = pending.pop()
        if current.name in visited:
            continue
        visited.add(current.name)
        for candidate in layout.main_aisles:
            if (
                candidate.name not in visited
                and current.area.touches_or_intersects(candidate.area)
            ):
                pending.append(candidate)
    return len(visited) == len(layout.main_aisles)
