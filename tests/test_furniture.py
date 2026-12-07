from geometry.furniture import evaluate_furniture
from geometry.layout import CafeteriaLayout
from models.obstacle import Obstacle
from models.rectangle import Rectangle
from models.table import Table


def empty_layout() -> CafeteriaLayout:
    return CafeteriaLayout(Rectangle(0, 0, 90, 100), (), (), ())


def test_isolated_table_can_have_four_chairs() -> None:
    result = evaluate_furniture(empty_layout(), [Table(30, 30)])
    assert result.usable_chair_count == 4
    assert result.useless_tables == set()


def test_two_joined_tables_have_six_chairs() -> None:
    result = evaluate_furniture(empty_layout(), [Table(30, 30), Table(39, 30)])
    assert result.usable_chair_count == 6
    assert len(result.chairs_by_table[0]) == 3
    assert len(result.chairs_by_table[1]) == 3


def test_overlapping_tables_are_invalid() -> None:
    result = evaluate_furniture(empty_layout(), [Table(30, 30), Table(35, 30)])
    assert result.invalid_tables == {0, 1}
    assert result.usable_chair_count == 0


def test_table_colliding_with_obstacle_is_invalid() -> None:
    layout = CafeteriaLayout(
        Rectangle(0, 0, 90, 100),
        (Obstacle("pilar", "pillar", Rectangle(30, 30, 3, 3)),),
        (),
        (),
    )
    result = evaluate_furniture(layout, [Table(30, 30)])
    assert result.invalid_tables == {0}


def test_wall_blocks_a_chair_but_not_the_table() -> None:
    result = evaluate_furniture(empty_layout(), [Table(0, 20)])
    assert result.usable_chair_count == 3


def test_reserved_area_blocks_a_chair() -> None:
    reserved = (Rectangle(30, 21, 9, 5),)
    result = evaluate_furniture(empty_layout(), [Table(30, 30)], reserved)
    assert result.usable_chair_count == 3


def test_functional_overlap_discards_later_chair() -> None:
    # La silla este de la primera mesa y la oeste de la segunda comparten zona.
    tables = [Table(20, 30), Table(38, 30)]
    result = evaluate_furniture(empty_layout(), tables)
    assert result.usable_chair_count == 7
    functional = [chair.functional_area for chair in result.usable_chairs]
    for index, area in enumerate(functional):
        assert all(not area.intersects(other) for other in functional[index + 1 :])


def test_table_without_any_chair_is_marked_useless() -> None:
    table = Table(30, 30)
    reserved = (
        Rectangle(32, 21, 5, 9),  # norte
        Rectangle(32, 39, 5, 9),  # sur
        Rectangle(21, 32, 9, 5),  # oeste
        Rectangle(39, 32, 9, 5),  # este
    )
    result = evaluate_furniture(empty_layout(), [table], reserved)
    assert result.invalid_tables == set()
    assert result.useless_tables == {0}
    assert result.usable_chair_count == 0
