"""Modelo inicial de la fila de comensales."""

from dataclasses import dataclass, field

from models.rectangle import Rectangle


@dataclass
class QueueLayout:
    blocks: list[Rectangle] = field(default_factory=list)
