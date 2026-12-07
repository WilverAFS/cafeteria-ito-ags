import pytest

from config import GRID_LENGTH, GRID_WIDTH, cm_to_cells


def test_grid_dimensions() -> None:
    assert GRID_LENGTH == 280
    assert GRID_WIDTH == 200


def test_cm_to_cells_rounds_up() -> None:
    assert cm_to_cells(25) == 3
    assert cm_to_cells(30) == 3
    assert cm_to_cells(70) == 7


def test_negative_dimension_is_rejected() -> None:
    with pytest.raises(ValueError):
        cm_to_cells(-1)
