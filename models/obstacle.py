"""Modelo de un obstáculo fijo del plano."""

from dataclasses import dataclass

from models.rectangle import Rectangle


@dataclass(frozen=True)
class Obstacle:
    name: str
    kind: str
    area: Rectangle
