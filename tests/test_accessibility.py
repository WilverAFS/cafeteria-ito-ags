import numpy as np

from geometry.accessibility import (
    clearance_mask,
    evaluate_accessibility,
    main_aisle_continuous,
    reachable_points,
)
from geometry.furniture import FurnitureEvaluation, create_chair
from geometry.layout import CafeteriaLayout
from models.aisle import AisleSegment
from models.chair import Side
from models.door import Door
from models.rectangle import Rectangle
from models.table import Table


def corridor_layout() -> CafeteriaLayout:
    bounds = Rectangle(0, 0, 50, 50)
    doors = (
        Door("izquierda", Rectangle(0, 20, 1, 10), Rectangle(0, 15, 20, 20), True, True),
        Door("derecha", Rectangle(49, 20, 1, 10), Rectangle(30, 15, 20, 20), True, True),
    )
    aisles = (AisleSegment("principal", Rectangle(0, 15, 50, 20)),)
    return CafeteriaLayout(bounds, (), doors, aisles)


def test_bfs_reaches_connected_cells() -> None:
    mask = np.ones((5, 5), dtype=bool)
    mask[:, 2] = False
    reached = reachable_points(mask, {(0, 0)})
    assert (1, 4) in reached
    assert (4, 4) not in reached


def test_clearance_rejects_corridor_narrower_than_seven_cells() -> None:
    walkable = np.zeros((20, 20), dtype=bool)
    walkable[:, 7:13] = True
    assert not clearance_mask(walkable, 7).any()
    walkable[:, 7:14] = True
    assert clearance_mask(walkable, 7).any()


def test_main_aisle_connects_external_doors() -> None:
    layout = corridor_layout()
    walkable = np.ones((50, 50), dtype=bool)
    assert main_aisle_continuous(layout, walkable)
    walkable[:, 25] = False
    assert not main_aisle_continuous(layout, walkable)


def test_accessible_chair_reaches_main_aisle() -> None:
    layout = corridor_layout()
    table = Table(20, 36)
    chair = create_chair(0, table, Side.NORTH)
    furniture = FurnitureEvaluation(
        valid_tables={0}, chairs_by_table={0: [chair]}
    )
    result = evaluate_accessibility(layout, [table], furniture)
    assert chair in result.accessible_chairs
    assert chair not in result.inaccessible_chairs


def test_blocked_chair_reports_explicit_violation() -> None:
    layout = corridor_layout()
    table = Table(20, 36)
    chair = create_chair(0, table, Side.SOUTH)
    furniture = FurnitureEvaluation(
        valid_tables={0}, chairs_by_table={0: [chair]}
    )
    # El área funcional queda debajo de la mesa y sin conexión al corredor.
    result = evaluate_accessibility(layout, [table], furniture)
    assert chair in result.inaccessible_chairs
    assert any("sin acceso secundario" in item for item in result.violations)
