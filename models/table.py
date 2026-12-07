"""Modelo de mesa cuadrada y sus lados disponibles."""

from dataclasses import dataclass

from config import TABLE_SIDE_CM, cm_to_cells
from models.chair import Side
from models.rectangle import Rectangle


@dataclass
class Table:
    x: int
    y: int
    active: bool = True

    @property
    def area(self) -> Rectangle:
        side = cm_to_cells(TABLE_SIDE_CM)
        return Rectangle(self.x, self.y, side, side)


def shared_side(first: Table, second: Table) -> Side | None:
    """Devuelve el lado completo de `first` compartido con `second`.

    El simple contacto por una esquina o el contacto parcial no forma una
    agrupación válida y, por tanto, no ocupa un lado completo de la mesa.
    """
    a = first.area
    b = second.area
    same_vertical_span = a.y == b.y and a.height == b.height
    same_horizontal_span = a.x == b.x and a.width == b.width

    if same_vertical_span and a.right == b.x:
        return Side.EAST
    if same_vertical_span and b.right == a.x:
        return Side.WEST
    if same_horizontal_span and a.bottom == b.y:
        return Side.SOUTH
    if same_horizontal_span and b.bottom == a.y:
        return Side.NORTH
    return None


def occupied_sides(table_index: int, tables: list[Table]) -> set[Side]:
    """Obtiene los lados de una mesa ocupados por mesas adyacentes."""
    table = tables[table_index]
    result: set[Side] = set()
    if not table.active:
        return result
    for other_index, other in enumerate(tables):
        if other_index == table_index or not other.active:
            continue
        side = shared_side(table, other)
        if side is not None:
            result.add(side)
    return result
