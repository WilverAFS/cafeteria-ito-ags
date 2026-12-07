"""Configuración inicial del optimizador de la cafetería del ITO."""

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
    """Convierte centímetros a celdas, redondeando hacia arriba."""
    return (value_cm + CELL_SIZE_CM - 1) // CELL_SIZE_CM


GRID_LENGTH = cm_to_cells(CAFETERIA_LENGTH_CM)
GRID_WIDTH = cm_to_cells(CAFETERIA_WIDTH_CM)
