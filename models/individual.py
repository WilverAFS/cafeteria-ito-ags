"""Representación inicial de un individuo del AGS."""

from dataclasses import dataclass, field

from models.table import Table


@dataclass
class Individual:
    tables: list[Table] = field(default_factory=list)
    valid: bool = False
    usable_chairs: int = 0
    violations: list[str] = field(default_factory=list)

    @property
    def active_tables(self) -> int:
        return sum(table.active for table in self.tables)

    @property
    def fitness(self) -> tuple[int, int]:
        if not self.valid:
            return (-1, 0)
        return (self.usable_chairs, -self.active_tables)
