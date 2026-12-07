from geometry.grid import CellType, Grid
from geometry.layout import build_default_layout


def test_grid_shape() -> None:
    assert Grid().shape == (280, 200)


def test_grid_contains_fixed_regions() -> None:
    grid = Grid.from_layout(build_default_layout())
    assert grid.count(CellType.OBSTACLE) > 0
    assert grid.count(CellType.DOOR_CLEARANCE) > 0
    assert grid.count(CellType.MAIN_AISLE) > 0
    assert grid.count(CellType.DOOR) > 0
