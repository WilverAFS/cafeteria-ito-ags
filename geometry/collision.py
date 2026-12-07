"""Funciones iniciales para detectar colisiones."""

from collections.abc import Iterable

from models.rectangle import Rectangle


def intersects_any(area: Rectangle, occupied: Iterable[Rectangle]) -> bool:
    return any(area.intersects(other) for other in occupied)
