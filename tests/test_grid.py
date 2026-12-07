from geometry.grid import Grid


def test_grid_shape() -> None:
    grid = Grid()
    assert grid.shape == (90, 100)
