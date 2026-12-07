"""Cuadrícula etiquetada de la cafetería."""

from enum import IntEnum

import numpy as np

from config import GRID_LENGTH, GRID_WIDTH
from geometry.layout import CafeteriaLayout
from models.rectangle import Rectangle


class CellType(IntEnum):
    EMPTY = 0
    OBSTACLE = 1
    DOOR_CLEARANCE = 2
    MAIN_AISLE = 3
    DOOR = 4


class Grid:
    def __init__(self) -> None:
        self.cells = np.full((GRID_LENGTH, GRID_WIDTH), CellType.EMPTY, dtype=np.int8)

    @property
    def shape(self) -> tuple[int, int]:
        return self.cells.shape

    def paint(self, area: Rectangle, value: CellType) -> None:
        self.cells[area.y : area.bottom, area.x : area.right] = int(value)

    @classmethod
    def from_layout(cls, layout: CafeteriaLayout) -> "Grid":
        grid = cls()
        # El orden establece precedencia visual: obstáculos, pasillo, áreas de
        # seguridad y finalmente la abertura de puerta.
        for obstacle in layout.obstacles:
            grid.paint(obstacle.area, CellType.OBSTACLE)
        for aisle in layout.main_aisles:
            grid.paint(aisle.area, CellType.MAIN_AISLE)
        for door in layout.doors:
            grid.paint(door.clearance_area, CellType.DOOR_CLEARANCE)
            grid.paint(door.area, CellType.DOOR)
        return grid

    def count(self, value: CellType) -> int:
        return int(np.count_nonzero(self.cells == int(value)))
