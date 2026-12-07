"""Configuración centralizada del plano aproximado de la cafetería del ITO.

Todas las coordenadas y dimensiones se expresan en centímetros. El módulo
`geometry.layout` las convierte a celdas para construir el plano discreto.
"""

from dataclasses import dataclass
from math import ceil

CAFETERIA_LENGTH_CM = 1000
CAFETERIA_WIDTH_CM = 900
CELL_SIZE_CM = 10

TABLE_SIDE_CM = 90
CHAIR_WIDTH_CM = 50
CHAIR_DEPTH_CM = 50
CHAIR_FUNCTIONAL_DEPTH_CM = 90

MAIN_AISLE_WIDTH_CM = 200
SECONDARY_AISLE_WIDTH_CM = 70
EXTERNAL_DOOR_CLEARANCE_CM = 200
INTERNAL_DOOR_CLEARANCE_CM = 150

QUEUE_BLOCK_SIDE_CM = 100
QUEUE_BLOCK_COUNT = 4
MAX_TABLE_GENES = 100


def cm_to_cells(value_cm: int) -> int:
    """Convierte centímetros a celdas y redondea hacia arriba."""
    if value_cm < 0:
        raise ValueError("La dimensión no puede ser negativa")
    return ceil(value_cm / CELL_SIZE_CM)


GRID_LENGTH = cm_to_cells(CAFETERIA_LENGTH_CM)
GRID_WIDTH = cm_to_cells(CAFETERIA_WIDTH_CM)


@dataclass(frozen=True)
class RectConfig:
    """Rectángulo configurable expresado en centímetros."""

    name: str
    kind: str
    x_cm: int
    y_cm: int
    width_cm: int
    height_cm: int


# Coordenadas iniciales aproximadas derivadas del plano. El origen (0, 0) se
# ubica en la esquina superior izquierda del área rectangular de la cafetería.
FIXED_OBSTACLES = (
    RectConfig("cocina", "kitchen", 0, 840, 760, 160),
    RectConfig("banos", "bathroom", 756, 800, 144, 200),
    RectConfig("platos_sucios", "dirty_dishes", 834, 745, 66, 40),
    RectConfig("mostrador", "counter", 378, 810, 144, 60),
    RectConfig("entrega", "delivery", 629, 820, 72, 40),
    RectConfig("pilar_1", "pillar", 120, 190, 30, 30),
    RectConfig("pilar_2", "pillar", 120, 400, 30, 30),
    RectConfig("pilar_3", "pillar", 312, 190, 30, 30),
    RectConfig("pilar_4", "pillar", 312, 400, 30, 30),
    RectConfig("pilar_5", "pillar", 576, 190, 30, 30),
    RectConfig("pilar_6", "pillar", 576, 400, 30, 30),
    RectConfig("pilar_7", "pillar", 768, 190, 30, 30),
    RectConfig("pilar_8", "pillar", 768, 400, 30, 30),
)

# Las puertas son aberturas de referencia; sus áreas de seguridad se orientan
# hacia el interior de la cafetería.
DOORS = (
    RectConfig("puerta_exterior_izquierda", "external_diners", 0, 530, 10, 80),
    RectConfig("puerta_exterior_derecha", "external_diners", 890, 530, 10, 80),
    RectConfig("puerta_exterior_superior", "external_diners", 390, 0, 110, 10),
    RectConfig("puerta_cocina", "internal_staff", 260, 830, 60, 10),
    RectConfig("puerta_bano", "internal_diners", 740, 800, 10, 60),
)

# Corredor principal fijo: tramo entre puertas laterales y ramal hacia la
# puerta superior y la zona de fila/mostrador. Los segmentos pueden solaparse.
MAIN_AISLE_SEGMENTS = (
    RectConfig("pasillo_principal_horizontal", "primary_aisle", 0, 470, 900, 200),
    RectConfig("pasillo_principal_vertical", "primary_aisle", 350, 0, 200, 820),
)
