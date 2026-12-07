"""Configuración centralizada del proyecto."""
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

# Parámetros iniciales del AGS, modificables por el usuario.
POPULATION_SIZE = 30
INITIAL_ACTIVE_TABLES_MIN = 2
INITIAL_ACTIVE_TABLES_MAX = 12
MAX_GENERATIONS = 20
STAGNATION_LIMIT = 3
TOURNAMENT_SIZE = 3
CROSSOVER_RATE = 0.85
MUTATION_RATE = 0.20
ELITE_COUNT = 2
REPAIR_ATTEMPTS = 20


def cm_to_cells(value_cm: int) -> int:
    if value_cm < 0:
        raise ValueError("La dimensión no puede ser negativa")
    return ceil(value_cm / CELL_SIZE_CM)

GRID_LENGTH = cm_to_cells(CAFETERIA_LENGTH_CM)
GRID_WIDTH = cm_to_cells(CAFETERIA_WIDTH_CM)

@dataclass(frozen=True)
class RectConfig:
    name: str
    kind: str
    x_cm: int
    y_cm: int
    width_cm: int
    height_cm: int

FIXED_OBSTACLES = (
    RectConfig("cocina", "kitchen", 0, 840, 760, 160),
    RectConfig("banos", "bathroom", 750, 800, 150, 200),
    RectConfig("platos_sucios", "dirty_dishes", 830, 745, 70, 40),
    RectConfig("mostrador", "counter", 378, 810, 144, 60),
    RectConfig("entrega", "delivery", 629, 820, 72, 40),
    *(RectConfig(f"pilar_{i+1}", "pillar", x, y, 30, 30)
      for i, (x, y) in enumerate(((120,190),(120,400),(312,190),(312,400),
                                  (576,190),(576,400),(768,190),(768,400)))),
)
DOORS = (
    RectConfig("puerta_exterior_izquierda", "external_diners", 0, 530, 10, 80),
    RectConfig("puerta_exterior_derecha", "external_diners", 890, 530, 10, 80),
    RectConfig("puerta_exterior_superior", "external_diners", 390, 0, 110, 10),
    RectConfig("puerta_cocina", "internal_staff", 260, 830, 60, 10),
    RectConfig("puerta_bano", "internal_diners", 740, 800, 10, 60),
)
MAIN_AISLE_SEGMENTS = (
    RectConfig("pasillo_principal_horizontal", "primary_aisle", 0, 470, 900, 200),
    RectConfig("pasillo_principal_vertical", "primary_aisle", 350, 0, 200, 820),
)
