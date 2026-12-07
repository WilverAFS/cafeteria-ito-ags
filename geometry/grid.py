"""Representación inicial de la cuadrícula."""

import numpy as np

from config import GRID_LENGTH, GRID_WIDTH


class Grid:
    def __init__(self) -> None:
        self.cells = np.zeros((GRID_WIDTH, GRID_LENGTH), dtype=np.int8)

    @property
    def shape(self) -> tuple[int, int]:
        return self.cells.shape
