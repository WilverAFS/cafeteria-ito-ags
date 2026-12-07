"""Configuración centralizada del proyecto."""
from dataclasses import dataclass
from math import ceil

CAFETERIA_LENGTH_CM = 2800
CAFETERIA_WIDTH_CM = 2000
CELL_SIZE_CM = 10
TABLE_SIDE_CM = 80
CHAIR_WIDTH_CM = 50
CHAIR_DEPTH_CM = 50
CHAIR_FUNCTIONAL_DEPTH_CM = 90
MAIN_AISLE_WIDTH_CM = 150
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

# Plano aproximado 20 x 28 m. La cocina (12 x 6 m) y los baños (8 x 6 m)
# ocupan juntos el muro inferior. La ventana del mostrador (4 m, centrada)
# es una abertura en el muro norte de la cocina, no un bloque: el AGS la
# trata como el punto al que debe llegar la fila. El pasillo principal
# (150 cm) conserva su borde sur en el 67% del largo para que la fila de
# 4 bloques alcance desde la ventana hasta el pasillo.
FIXED_OBSTACLES = (
    RectConfig("cocina", "kitchen", 0, 2200, 1200, 600),
    RectConfig("banos", "bathroom", 1200, 2200, 800, 600),
    RectConfig("platos_sucios", "dirty_dishes", 1620, 2150, 70, 40),
    RectConfig("ventana_mostrador", "service_window", 800, 2190, 400, 10),
    RectConfig("entrega", "delivery", 600, 2180, 72, 40),
    *(RectConfig(f"pilar_{i+1}", "pillar", x, y, 55, 30)
      for i, (x, y) in enumerate(((270,530),(690,530),(1280,530),(1710,530),
                                  (270,1120),(690,1120),(1280,1120),(1710,1120)))),
)
DOORS = (
    RectConfig("puerta_exterior_izquierda", "external_diners", 0, 1740, 10, 150),
    RectConfig("puerta_exterior_derecha", "external_diners", 1990, 1740, 10, 150),
    RectConfig("puerta_exterior_superior", "external_diners", 925, 0, 150, 10),
    RectConfig("puerta_cocina", "internal_staff", 130, 2190, 60, 10),
    RectConfig("puerta_bano", "internal_diners", 1190, 2240, 10, 60),
)
MAIN_AISLE_SEGMENTS = (
    RectConfig("pasillo_principal_horizontal", "primary_aisle", 0, 1740, 2000, 150),
    RectConfig("pasillo_principal_vertical", "primary_aisle", 925, 0, 150, 1890),
)
