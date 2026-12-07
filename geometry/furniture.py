"""Generación y evaluación geométrica de mesas y sillas."""

from dataclasses import dataclass, field

from config import (
    CHAIR_DEPTH_CM,
    CHAIR_FUNCTIONAL_DEPTH_CM,
    CHAIR_WIDTH_CM,
    cm_to_cells,
)
from geometry.collision import intersects_any, overlapping_table_pairs
from geometry.layout import CafeteriaLayout
from models.chair import Chair, Side
from models.rectangle import Rectangle
from models.table import Table, occupied_sides


@dataclass
class FurnitureEvaluation:
    """Resultado de validar una distribución de mesas en la etapa 2."""

    valid_tables: set[int] = field(default_factory=set)
    invalid_tables: set[int] = field(default_factory=set)
    useless_tables: set[int] = field(default_factory=set)
    chairs_by_table: dict[int, list[Chair]] = field(default_factory=dict)
    occupied_sides_by_table: dict[int, set[Side]] = field(default_factory=dict)
    violations: list[str] = field(default_factory=list)

    @property
    def usable_chairs(self) -> list[Chair]:
        return [chair for chairs in self.chairs_by_table.values() for chair in chairs]

    @property
    def usable_chair_count(self) -> int:
        return len(self.usable_chairs)


SIDES = (Side.NORTH, Side.SOUTH, Side.EAST, Side.WEST)


def _center_offset(total: int, item: int) -> int:
    return (total - item) // 2


def create_chair(table_index: int, table: Table, side: Side) -> Chair:
    """Construye las áreas física y funcional de una silla por lado."""
    area = table.area
    width = cm_to_cells(CHAIR_WIDTH_CM)
    depth = cm_to_cells(CHAIR_DEPTH_CM)
    functional_depth = cm_to_cells(CHAIR_FUNCTIONAL_DEPTH_CM)

    if side in (Side.NORTH, Side.SOUTH):
        x = area.x + _center_offset(area.width, width)
        physical_y = area.y - depth if side == Side.NORTH else area.bottom
        functional_y = area.y - functional_depth if side == Side.NORTH else area.bottom
        physical = Rectangle(x, physical_y, width, depth)
        functional = Rectangle(x, functional_y, width, functional_depth)
    else:
        y = area.y + _center_offset(area.height, width)
        physical_x = area.x - depth if side == Side.WEST else area.right
        functional_x = area.x - functional_depth if side == Side.WEST else area.right
        physical = Rectangle(physical_x, y, depth, width)
        functional = Rectangle(functional_x, y, functional_depth, width)

    return Chair(table_index, side, physical, functional)


def _forbidden_areas(
    layout: CafeteriaLayout,
    reserved_areas: tuple[Rectangle, ...],
) -> tuple[Rectangle, ...]:
    """Regiones donde no se permite colocar mesas ni sillas."""
    return (
        *(obstacle.area for obstacle in layout.obstacles),
        *(door.clearance_area for door in layout.doors),
        *(aisle.area for aisle in layout.main_aisles),
        *reserved_areas,
    )


def _chair_static_rejection(
    chair: Chair,
    layout: CafeteriaLayout,
    tables: list[Table],
    forbidden: tuple[Rectangle, ...],
) -> str | None:
    if not chair.functional_area.is_inside(layout.bounds):
        return "fuera de los límites"
    if intersects_any(chair.functional_area, forbidden):
        return "invade una región reservada"
    other_tables = (
        table.area
        for index, table in enumerate(tables)
        if index != chair.table_index and table.active
    )
    if intersects_any(chair.functional_area, other_tables):
        return "colisiona con otra mesa"
    return None


def evaluate_furniture(
    layout: CafeteriaLayout,
    tables: list[Table],
    reserved_areas: tuple[Rectangle, ...] = (),
) -> FurnitureEvaluation:
    """Evalúa mesas y selecciona sillas utilizables sin superposición funcional.

    La selección de sillas es determinista: se recorren las mesas por índice y
    sus lados en orden norte, sur, este y oeste. Una silla válida se conserva
    si su rectángulo funcional no intersecta el de otra silla ya seleccionada.
    """
    result = FurnitureEvaluation()
    forbidden = _forbidden_areas(layout, reserved_areas)
    overlap_pairs = overlapping_table_pairs(tables)
    overlap_indexes = {index for pair in overlap_pairs for index in pair}

    for first, second in overlap_pairs:
        result.violations.append(f"Mesas {first} y {second} superpuestas")

    for index, table in enumerate(tables):
        if not table.active:
            continue
        result.occupied_sides_by_table[index] = occupied_sides(index, tables)
        if not table.area.is_inside(layout.bounds):
            result.invalid_tables.add(index)
            result.violations.append(f"Mesa {index} fuera de los límites")
        elif index in overlap_indexes:
            result.invalid_tables.add(index)
        elif intersects_any(table.area, forbidden):
            result.invalid_tables.add(index)
            result.violations.append(f"Mesa {index} invade una región reservada")
        else:
            result.valid_tables.add(index)

    selected_functional_areas: list[Rectangle] = []
    for index in sorted(result.valid_tables):
        table = tables[index]
        chairs: list[Chair] = []
        occupied = result.occupied_sides_by_table[index]
        for side in SIDES:
            if side in occupied:
                continue
            chair = create_chair(index, table, side)
            rejection = _chair_static_rejection(chair, layout, tables, forbidden)
            if rejection is not None:
                result.violations.append(
                    f"Silla {side.value} de mesa {index}: {rejection}"
                )
                continue
            if intersects_any(chair.functional_area, selected_functional_areas):
                result.violations.append(
                    f"Silla {side.value} de mesa {index}: "
                    "superposición funcional con otra silla"
                )
                continue
            chairs.append(chair)
            selected_functional_areas.append(chair.functional_area)
        result.chairs_by_table[index] = chairs
        if not chairs:
            result.useless_tables.add(index)
            result.violations.append(f"Mesa {index} sin sillas utilizables")

    return result
