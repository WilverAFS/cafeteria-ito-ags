"""Modelo inicial para segmentos de pasillo."""

from dataclasses import dataclass

from models.rectangle import Rectangle


@dataclass(frozen=True)
class AisleSegment:
    name: str
    area: Rectangle
    primary: bool
