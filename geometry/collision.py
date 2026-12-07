"""Funciones para detectar colisiones entre elementos del plano."""

from collections.abc import Iterable

from models.rectangle import Rectangle
from models.table import Table


def intersects_any(area: Rectangle, occupied: Iterable[Rectangle]) -> bool:
    return any(area.intersects(other) for other in occupied)


def overlapping_table_pairs(tables: list[Table]) -> list[tuple[int, int]]:
    """Devuelve los pares de mesas activas que se superponen."""
    pairs: list[tuple[int, int]] = []
    for first_index, first in enumerate(tables):
        if not first.active:
            continue
        for second_index in range(first_index + 1, len(tables)):
            second = tables[second_index]
            if second.active and first.area.intersects(second.area):
                pairs.append((first_index, second_index))
    return pairs
