"""Modelo y reglas de la fila de comensales."""

from dataclasses import dataclass

from models.rectangle import Rectangle


@dataclass(frozen=True)
class QueueLayout:
    blocks: tuple[Rectangle, ...]

    @property
    def areas(self) -> tuple[Rectangle, ...]:
        return self.blocks

    def neighbor_counts(self) -> tuple[int, ...]:
        """Cuenta vecinos unidos por un lado completo para cada bloque."""
        counts: list[int] = []
        for index, block in enumerate(self.blocks):
            count = 0
            for other_index, other in enumerate(self.blocks):
                if index != other_index and share_complete_side(block, other):
                    count += 1
            counts.append(count)
        return tuple(counts)

    def endpoints(self) -> tuple[Rectangle, ...]:
        counts = self.neighbor_counts()
        return tuple(block for block, count in zip(self.blocks, counts) if count == 1)

    def is_path(self) -> bool:
        """Valida una trayectoria conectada, sin ciclos ni bifurcaciones."""
        if len(self.blocks) != 4 or len(set(self.blocks)) != 4:
            return False
        counts = self.neighbor_counts()
        return sorted(counts) == [1, 1, 2, 2]


def share_complete_side(first: Rectangle, second: Rectangle) -> bool:
    same_size = first.width == second.width and first.height == second.height
    horizontal = (
        first.y == second.y
        and first.height == second.height
        and (first.right == second.x or second.right == first.x)
    )
    vertical = (
        first.x == second.x
        and first.width == second.width
        and (first.bottom == second.y or second.bottom == first.y)
    )
    return same_size and (horizontal or vertical)
