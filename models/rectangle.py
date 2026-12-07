"""Primitiva rectangular para objetos del plano discreto."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Rectangle:
    x: int
    y: int
    width: int
    height: int

    def __post_init__(self) -> None:
        if self.width <= 0 or self.height <= 0:
            raise ValueError("El ancho y el alto deben ser positivos")

    @property
    def right(self) -> int:
        return self.x + self.width

    @property
    def bottom(self) -> int:
        return self.y + self.height

    def intersects(self, other: "Rectangle") -> bool:
        """Devuelve True solo cuando existe superposición de área."""
        return not (
            self.right <= other.x
            or other.right <= self.x
            or self.bottom <= other.y
            or other.bottom <= self.y
        )

    def touches_or_intersects(self, other: "Rectangle") -> bool:
        return not (
            self.right < other.x
            or other.right < self.x
            or self.bottom < other.y
            or other.bottom < self.y
        )

    def is_inside(self, container: "Rectangle") -> bool:
        return (
            self.x >= container.x
            and self.y >= container.y
            and self.right <= container.right
            and self.bottom <= container.bottom
        )
