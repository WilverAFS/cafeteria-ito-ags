"""Primitiva rectangular para objetos del plano."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Rectangle:
    x: int
    y: int
    width: int
    height: int

    @property
    def right(self) -> int:
        return self.x + self.width

    @property
    def top(self) -> int:
        return self.y + self.height

    def intersects(self, other: "Rectangle") -> bool:
        return not (
            self.right <= other.x
            or other.right <= self.x
            or self.top <= other.y
            or other.top <= self.y
        )

    def is_inside(self, container: "Rectangle") -> bool:
        return (
            self.x >= container.x
            and self.y >= container.y
            and self.right <= container.right
            and self.top <= container.top
        )
