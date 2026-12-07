"""Modelo inicial de puerta y área de seguridad."""

from dataclasses import dataclass

from models.rectangle import Rectangle


@dataclass(frozen=True)
class Door:
    name: str
    area: Rectangle
    clearance_area: Rectangle
    external: bool
    diners_access: bool
