"""Modelo inicial de una silla generada alrededor de una mesa."""

from dataclasses import dataclass
from enum import Enum

from models.rectangle import Rectangle


class Side(str, Enum):
    NORTH = "north"
    SOUTH = "south"
    EAST = "east"
    WEST = "west"


@dataclass(frozen=True)
class Chair:
    table_index: int
    side: Side
    physical_area: Rectangle
    functional_area: Rectangle
