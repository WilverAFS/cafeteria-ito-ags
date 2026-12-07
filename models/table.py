"""Modelo inicial de una mesa."""

from dataclasses import dataclass

from config import TABLE_SIDE_CM, cm_to_cells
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
