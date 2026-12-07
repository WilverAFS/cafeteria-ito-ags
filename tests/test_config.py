from config import GRID_LENGTH, GRID_WIDTH, cm_to_cells


def test_grid_dimensions() -> None:
    assert GRID_LENGTH == 100
    assert GRID_WIDTH == 90


def test_cm_to_cells_rounds_up() -> None:
    assert cm_to_cells(25) == 3
    assert cm_to_cells(30) == 3
    assert cm_to_cells(70) == 7
