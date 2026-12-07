"""Modelo de silla generada automáticamente alrededor de una mesa."""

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


@dataclass(frozen=True)
class ChairCandidate:
    """Silla candidata antes de validar colisiones y límites."""

    chair: Chair
    rejection_reason: str | None = None

    @property
    def usable(self) -> bool:
        return self.rejection_reason is None
