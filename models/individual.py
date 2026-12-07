"""Representación de un individuo del AGS."""
from dataclasses import dataclass, field
from copy import deepcopy
from models.table import Table

@dataclass
class Individual:
    tables: list[Table] = field(default_factory=list)
    valid: bool = False
    usable_chairs: int = 0
    violations: list[str] = field(default_factory=list)
    # Última evaluación completa (firma, mobiliario, accesibilidad). La
    # reparación ya evalúa al individuo; guardarla evita repetir el mismo
    # cálculo en la evaluación de aptitud cuando nada cambió.
    _evaluation: tuple | None = field(default=None, repr=False, compare=False)

    @property
    def active_tables(self) -> int:
        return sum(table.active for table in self.tables)

    @property
    def fitness(self) -> tuple[int, int]:
        return (self.usable_chairs, -self.active_tables) if self.valid else (-1, -self.active_tables)

    def clone(self) -> "Individual":
        return deepcopy(self)

    def signature(self) -> tuple[tuple[int, int, bool], ...]:
        return tuple((table.x, table.y, table.active) for table in self.tables)
