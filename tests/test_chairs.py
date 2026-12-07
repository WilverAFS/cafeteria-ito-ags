from geometry.furniture import create_chair
from models.chair import Side
from models.table import Table


def test_chair_dimensions_and_position() -> None:
    table = Table(20, 20)
    north = create_chair(0, table, Side.NORTH)
    east = create_chair(0, table, Side.EAST)

    assert north.physical_area.width == 5
    assert north.physical_area.height == 5
    assert north.functional_area.height == 9
    assert north.physical_area.bottom == table.area.y

    assert east.physical_area.width == 5
    assert east.physical_area.height == 5
    assert east.functional_area.width == 9
    assert east.physical_area.x == table.area.right
